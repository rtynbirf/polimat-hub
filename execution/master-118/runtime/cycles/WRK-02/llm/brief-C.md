Rewrite `.github/workflows/master118-agent-worker.yml` for repository rtynbirf/polimat-hub. The hosted-Copilot executor is being removed (owner decision: the account's own LLM is used instead, through an OpenAI-compatible chat API).

Requirements:
1. Remove the step `Install GitHub Copilot CLI` (npm install --global @github/copilot) entirely.
2. Remove the `actions/setup-node` step entirely (python3 is preinstalled on ubuntu-latest).
3. Replace the step `Execute bounded task with Copilot` with a step named `Execute bounded task with account LLM executor` that runs:
   python3 execution/master-118/runtime/llm_agent.py --task-file .agent-evidence/task.md --out-dir .agent-evidence/llm --rounds 3
   with env: LLM_API_KEY: ${{ secrets.GH_PAT }}, LLM_BASE_URL: https://models.github.ai/inference, LLM_MODEL: openai/gpt-4o-mini, plus TASK_ID/TASK_DESCRIPTION/TARGET_BRANCH passthrough exactly like the old step had.
4. Remove the COPILOT_GITHUB_TOKEN secret reference and its `test -n` guard from that step.
5. Keep EVERYTHING else byte-identical: name, on/workflow_dispatch inputs, permissions, concurrency, checkout with persist-credentials: false and fetch-depth: 0, the task-manifest validation step, the dispatcher claim step, the isolated-workspace step, the `Validate diff and create evidence` step, the `Publish task branch and open PR` step, the `Upload reproducible evidence` step, all `if:`, all env blocks.
6. Output ONLY the complete new YAML file. No commentary, no markdown fences around the whole file except the single required code fence.

The current file content follows:

----
name: master118-agent-worker
on:
  workflow_dispatch:
    inputs:
      task_id:
        description: Task ID from execution/master-118/tasks.json
        required: true
        type: string
      task_description:
        description: Concrete bounded task instructions
        required: true
        type: string
      target_branch:
        description: Base branch for the task PR
        required: true
        default: main
        type: string
permissions:
  contents: write
  pull-requests: write
  issues: read
concurrency:
  group: master118-agent-${{ inputs.task_id }}
  cancel-in-progress: false
jobs:
  execute:
    runs-on: ubuntu-latest
    timeout-minutes: 45
    steps:
      - name: Checkout trusted base
        uses: actions/checkout@v4
        with:
          ref: ${{ inputs.target_branch }}
          persist-credentials: false
          fetch-depth: 0
      - uses: actions/setup-node@v4
        with:
          node-version: '22'
      - name: Install GitHub Copilot CLI
        run: npm install --global @github/copilot
      - name: Validate task manifest and inputs
        env:
          TASK_ID: ${{ inputs.task_id }}
          TASK_DESCRIPTION: ${{ inputs.task_description }}
          TARGET_BRANCH: ${{ inputs.target_branch }}
        run: |
          set -euo pipefail
          [[ "$TASK_ID" =~ ^[A-Z][A-Z0-9-]{1,31}$ ]] || { echo "Invalid task ID"; exit 1; }
          [[ ${#TASK_DESCRIPTION} -ge 20 && ${#TASK_DESCRIPTION} -le 4000 ]] || { echo "Task description must be 20..4000 characters"; exit 1; }
          git check-ref-format --branch "$TARGET_BRANCH"
          [[ "$TARGET_BRANCH" == "main" ]] || { echo "Worker currently supports main as its only publication base"; exit 1; }
          python3 - "$TASK_ID" <<'PY'
          import json, sys
          task_id = sys.argv[1]
          tasks = json.load(open("execution/master-118/tasks.json", encoding="utf-8"))["tasks"]
          matches = [t for t in tasks if t.get("id") == task_id]
          if len(matches) != 1:
              raise SystemExit(f"Task {task_id} is absent or duplicated in tasks.json")
          task = matches[0]
          if task.get("repo") != "polimat-hub":
              raise SystemExit(f"Task {task_id} targets {task.get('repo')!r}, not this repository")
          if task.get("status") != "READY":
              raise SystemExit(f"Task {task_id} is not READY (status={task.get('status')})")
          if task.get("human_gate", False):
              raise SystemExit(f"Task {task_id} requires a human gate")
          by_id = {t["id"]: t for t in tasks}
          missing = [dep for dep in task.get("depends_on", []) if dep not in by_id]
          if missing:
              raise SystemExit(f"Task {task_id} has unknown dependencies: {missing}")
          blocked = [dep for dep in task.get("depends_on", []) if by_id[dep].get("status") != "DONE"]
          if blocked:
              raise SystemExit(f"Task {task_id} dependencies are not DONE: {blocked}")
          print(f"Accepted manifest task {task_id}: {task['title']}")
          PY
          mkdir -p .state .agent-evidence
          python3 execution/master-118/runtime/dispatcher.py --db .state/master118.sqlite3 claim \
            --worker "github-actions:${GITHUB_RUN_ID}" --task-id "$TASK_ID" --lease 2400 \
            > .agent-evidence/claim.json
          python3 -c 'import json; d=json.load(open(".agent-evidence/claim.json")); assert d and d.get("task_id") == __import__("os").environ["TASK_ID"]; print("dispatcher claim acquired")'
      - name: Prepare isolated workspace and task brief
        env:
          TASK_ID: ${{ inputs.task_id }}
          TASK_DESCRIPTION: ${{ inputs.task_description }}
          TARGET_BRANCH: ${{ inputs.target_branch }}
        run: |
          set -euo pipefail
          mkdir -p .agent-evidence
          printf '# Agent task\nID: %s\nBase branch: %s\n\n%s\n' "$TASK_ID" "$TARGET_BRANCH" "$TASK_DESCRIPTION" > .agent-evidence/task.md
          git config user.name "polymat-agent-worker"
          git config user.email "polymat-agent-worker@users.noreply.github.com"
          echo "TASK_BRANCH=agent/${TASK_ID}-${GITHUB_RUN_ID}" >> "$GITHUB_ENV"
      - name: Execute bounded task with Copilot
        env:
          COPILOT_GITHUB_TOKEN: ${{ secrets.COPILOT_GITHUB_TOKEN }}
          TASK_ID: ${{ inputs.task_id }}
          TASK_DESCRIPTION: ${{ inputs.task_description }}
          TARGET_BRANCH: ${{ inputs.target_branch }}
        run: |
          set -euo pipefail
          test -n "${COPILOT_GITHUB_TOKEN:-}" || { echo "COPILOT_GITHUB_TOKEN repository secret is not configured"; exit 1; }
          PROMPT="$(printf '%s\n' \
            'You are an implementation agent working in an ephemeral GitHub-hosted runner.' \
            'Implement ONLY the bounded task below in this checked-out repository.' \
            'Do not access other repositories, secrets, cloud metadata, or external credentials.' \
            'Do not modify CI permissions, workflows, branch protection, CODEOWNERS, or security policy.' \
            'Do not weaken, delete, or skip tests. Do not claim tests passed unless you ran them.' \
            'Keep changes minimal. Run relevant tests and record exact commands/results.' \
            'If requirements are ambiguous, unsafe, or impossible, make no speculative changes and explain the blocker.' \
            "Task ID: $TASK_ID" "Base: $TARGET_BRANCH" 'Task:' "$TASK_DESCRIPTION" \
            'At completion, leave intended source changes in the working tree; do not push or create a PR.')"
          # Non-interactive assisted approval plus a restricted tool set; no blanket allow-all.
          COPILOT_AUTO_UPDATE=false copilot -p "$PROMPT" \
            --available-tools='bash,edit,view,grep,glob' \
            --allow-tool='shell(python -m unittest),shell(git:*)' \
            --deny-tool='shell(git push)' \
            --assisted-approval --no-auto-update
      - name: Validate diff and create evidence
        env:
          GH_TOKEN: ${{ github.token }}
          TASK_ID: ${{ inputs.task_id }}
          TARGET_BRANCH: ${{ inputs.target_branch }}
        run: |
          set -euo pipefail
          git status --short
          test -n "$(git status --porcelain)" || { echo "Agent produced no changes"; exit 1; }
          # Enforce the protected-path policy in code; prompt instructions are not a security boundary.
          if git status --porcelain | grep -E '(^| )(.github/workflows/|CODEOWNERS$|\.github/CODEOWNERS$|.*branch-protection.*|.*security-policy.*)'; then
            echo "Agent modified a protected path; refusing publication" >&2
            exit 1
          fi
          git diff --check
          git add -A -- . ':!.agent-evidence'
          git diff --cached --binary > /tmp/agent.patch
          test -s /tmp/agent.patch || { echo "Agent patch is empty"; exit 1; }
          sha256sum /tmp/agent.patch > .agent-evidence/patch.sha256
          cp /tmp/agent.patch .agent-evidence/patch.diff
          git rev-parse HEAD > .agent-evidence/base-sha.txt
          git diff --cached --stat > .agent-evidence/diff-stat.txt
          {
            echo "## Agent evidence"
            echo "- Task: ${TASK_ID}"
            echo "- Base SHA: $(git rev-parse HEAD)"
            echo "- Runner: GitHub-hosted ephemeral ubuntu-latest"
            echo "- Patch SHA256: $(cut -d' ' -f1 .agent-evidence/patch.sha256)"
            echo "- Diff check: passed"
            echo "- Tests: see workflow logs; task-specific tests must be independently rerun"
          } > .agent-evidence/REPORT.md
          BRANCH="agent/${TASK_ID}-${GITHUB_RUN_ID}"
          git switch -c "$BRANCH"
          git add -A -- .agent-evidence
          git commit -m "agent(${TASK_ID}): implement bounded task"
          python3 - <<'PY'
          import json, os, subprocess
          base=open(".agent-evidence/base-sha.txt").read().strip()
          head=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
          json.dump({"task_id":os.environ["TASK_ID"],"base_sha":base,"head_sha":head,"test_results":["agent-reported results; independent verifier rerun required"],"patch_sha256":open(".agent-evidence/patch.sha256").read().split()[0]},open(".agent-evidence/submission.json","w"),indent=2)
          PY
          CLAIM_TOKEN="$(python3 -c 'import json; print(json.load(open(".agent-evidence/claim.json"))["claim_token"])')"
          python3 execution/master-118/runtime/dispatcher.py --db .state/master118.sqlite3 submit "$TASK_ID" \
            --worker "github-actions:${GITHUB_RUN_ID}" --token "$CLAIM_TOKEN" \
            --evidence .agent-evidence/submission.json
          cp .state/master118.sqlite3 .agent-evidence/dispatcher.sqlite3
      - name: Publish task branch and open PR
        env:
          GH_TOKEN: ${{ github.token }}
          TASK_ID: ${{ inputs.task_id }}
          TARGET_BRANCH: ${{ inputs.target_branch }}
        run: |
          set -euo pipefail
          BRANCH="agent/${TASK_ID}-${GITHUB_RUN_ID}"
          git push origin "$BRANCH"
          PR_URL="$(gh pr create --base "${TARGET_BRANCH}" --head "$BRANCH" \
            --title "agent(${TASK_ID}): implementation proposal" \
            --body-file .agent-evidence/REPORT.md)"
          printf '%s\n' "$PR_URL" > .agent-evidence/pr-url.txt
          PR_NUMBER="${PR_URL##*/}"
          [[ "$PR_NUMBER" =~ ^[0-9]+$ ]] || { echo "Could not parse created PR number" >&2; exit 1; }
          printf '{"number":%s,"url":"%s","head_branch":"%s","base_branch":"%s"}\n' \
            "$PR_NUMBER" "$PR_URL" "$BRANCH" "$TARGET_BRANCH" > .agent-evidence/pr.json
      - name: Upload reproducible evidence
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: master118-${{ inputs.task_id }}-evidence-${{ github.run_id }}
          path: .agent-evidence/
          if-no-files-found: warn
          retention-days: 30

----

Respond with EXACTLY ONE fenced ```yaml block containing the complete new file content.
