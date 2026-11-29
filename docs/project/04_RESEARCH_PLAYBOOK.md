# Research and data science playbook
Version 1.0 · 2026-11-29

## From scripture study to a visual story
1. Study the assigned passages and related official teachings. Identify a question that could help someone understand or apply a gospel principle.
2. State one learning objective. Ask whether a visual genuinely adds value beyond a verse reference.
3. Find primary sources. Record exact citations, source dates, versions and rights. Distinguish fact, interpretation, and proposed association.
4. Choose an approach: manual passage map, timeline, comparison, computational analysis, or scholarly context. Do not force numerical data onto a qualitative topic.
5. Define a reproducible method, run it if tools/data are available, inspect intermediate outputs, and log limitations.
6. Build a visual brief and claim ledger. Review scripture context and rights before generating public graphics.
7. Hand off to visual/editorial review. If a key claim cannot be established, narrow the graphic or leave it unpublished.

## Corpus checklist
- Edition/language, dates, scope, omissions, retrieval method, license and commit/checksum.
- Counting unit: verse, passage, talk, footnote, distinct citation, word/token, speaker or date.
- Parsing rules for abbreviations, multiple references, ranges and ambiguous references; keep a record of failures.
- Denominator: counts per 1,000 words, per talk, or per 100 footnotes only when appropriate. Show raw counts too; do not compare corpora with unknown coverage.
- Separate explicit citation, verbal quotation, textual similarity and editorial thematic link. Never label model-inferred relationships as explicit references.
- Normalize speaker roles at the date of the talk, if needed. Verify metadata; do not infer absent fields.
- For titles of Jesus Christ, document case, word boundaries, variants and ambiguous matches; manually review examples. Counts do not measure spiritual importance.

## Example pilot: scripture references in conference footnotes
Question: Which passages in a chosen Come, Follow Me reading are explicitly referenced in conference footnotes covered by a specified dataset?
Candidate: BYU-02, subject to rights checks. Pin revision. Inspect schema and years. Filter `is_scripture` using validated boolean values. Parse each `footnote_text` into zero or more normalized references; retain unmatched entries. Decide whether to count distinct footnotes mentioning a passage, distinct talk/passage pairs, or expanded verse occurrences. Do not double-count a range silently. A talk identifier may require more metadata than year/title; check uniqueness. Compare hand-labeled fixture examples, sample failures and reconcile counts. Verify selected talks in Gospel Library. Publish only actual computed results; label dataset cutoff and coverage. If rights or coverage block the pilot, create an original manual passage diagram with verified references instead.

## Reproducibility record
```
Research ID:
Question / learning objective:
Corpus version and rights:
Unit / numerator / denominator:
Inclusion and exclusion rules:
Parsing and classification approach:
Validation (fixtures, hand-checks, failures):
Command and environment:
Output files and hashes (if available):
Result:
Limitations:
What the result does NOT establish:
```

## Claim ledger template
| Claim ID | Proposed public claim | Claim type | Exact source / calculation | Evidence status | Rights status | Decision |
|---|---|---|---|---|---|---|
| C01 | [claim] | Canon / official teaching / historical / computed / editorial | [verse, URL, code output] | Pending | Unknown | Hold |

## Quality gates
A data graphic needs actual computed values, traceable input and clear definitions. A qualitative diagram needs verified references and a label that it is an editorial synthesis. A historical map needs uncertainty notes where places or routes are disputed; distinguish narrative locations from archaeological claims. A literary structure needs a clear method, not an implied proof of authorship. AI-assisted labels need manual review; do not invent evidence or cite AI output as authority.

## Learning partnership
When the owner wants to learn a method, give a small explanation, a runnable minimal example, and a task to complete before showing a full solution. For exploratory work, suggest pandas, Python, SQL, NetworkX or D3 only when justified. Keep research enjoyable; no forced benchmarks or career goals.
