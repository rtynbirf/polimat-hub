# 06 — Difference Engine: executable reference model

**Status:** EXPERIMENTAL / pure reference validator. Not a production coordinator, ledger, truth engine, signature verifier, or replacement for Nemoy, Lex Naturae, Factum, or existing SSOTs.

## Why this is a new synthesis

The engine joins four existing concerns into one explicit transition discipline:

1. GENESIS: a state changes under conditions and interaction.
2. ЗЕРНО: preserve unresolved difference; close only with a residue; derive the next question from what remains.
3. Мембрана: admission is a set of independently challengeable gates, with exact refusal locations.
4. Nemoy/LFS: append-only genealogy makes prior states and revisions recoverable.

The new unit is not a document, answer, score, or agent. It is a **transition with a declared difference, inquiry, action/verdict, evidence boundary, and residue**.

## State model

- OPEN: difference and inquiry are held; no closure is asserted.
- VERDICT_FACT: a scoped factual claim is supported by cited evidence and a verification method.
- VERDICT_DECISION: an authorized choice is recorded with alternatives and a review condition. A decision is not a fact.
- QUESTION_REGISTERED: a new question is explicitly derived from prior residue and carries a falsifier. It is not counted as emergence merely because it is novel-sounding.
- SUPERSEDED: a later entry revises an earlier verdict without deleting it.

The three closure types are intentionally disjoint. A registered question is a legitimate result, not a failed fact.

## Membrane

Five gates are represented: origin, integrity, evidence, independence, authority.

- Any explicit failed gate → REJECT_WITH_REASON, naming the exact gate.
- Any unknown gate without a failure → HOLD_FOR_EVIDENCE.
- All five reported true → ACCEPT_WITH_SCOPE.

The function classifies supplied results; it does not perform cryptographic, semantic, legal, or organizational verification. A reported PASS is not itself proof: the adapter must retain the exact verifier, evidence reference, scope, and verification result. A hash or receipt must never be treated as proof of truth, authorship, authority, or independence.

## Ownership boundary

The repository already has an append-only witness ledger and independent dossier/chain verification in Nemoy. The Difference Engine therefore does **not** create or own a second ledger, hash chain, receipt, or projection. It validates the transition envelope before an adapter hands it to the existing owner. Nemoy remains the genealogy/witness owner; Lex Naturae remains the claim/evidence validation owner; Factum retains its own state and pulse mechanisms. Any adapter must map to their live schemas rather than copy or replace them.

## Question emergence

The engine deliberately does not fabricate questions. It validates that a proposed next question names:
- its text and stable ID;
- the residue or prior transition from which it arose;
- a falsifier or observation that could defeat it.

Whether the question is genuinely new, useful, or important remains an empirical and human-review question. A novelty score cannot close that judgment.

## Integration boundary

This module is an executable contract probe in polimat-hub. It does not yet write to Nemoy or invoke GENESIS, Lex Naturae, Factum, ST-CKG, or Cell Swarm. Before a cross-repository adapter is built, their live schemas, refs, and test contracts must be mapped. No existing source of truth is copied or replaced.

## Tests

Run from repository root:

```bash
python -m unittest discover -s tests -p 'test_difference_engine.py' -v
```

10 tests cover three distinct closure types, required residue, question falsifier/derivation, exact membrane refusal, UNKNOWN and non-boolean handling, and precise localization of missing input. Ledger integrity is delegated to Nemoy's existing verifier rather than reimplemented here.
