# Review Response Helper Skill

A practical ChatGPT Skill for turning reviewer, editor, or advisor comments into structured response letters and revision plans.

It is designed for researchers who need point-by-point peer-review responses without invented manuscript changes, page numbers, experiments, citations, or claims.

## Quick Start

1. Copy this repository or the `SKILL.md` file into your ChatGPT/Codex Skills setup.
2. Paste reviewer, editor, or advisor comments.
3. Add any confirmed author context:
   - what has already been revised
   - what is planned but not finished
   - what cannot be done
   - available page/line/section details
4. Ask for an issue table, response letter, revision checklist, or all three.

Example prompt:

```text
Use this skill to parse the reviewer comments below.
Return an issue table, response letter draft, and revision checklist.
Do not claim changes were made unless I explicitly say they were done.
```

## Use Cases

- Parse messy reviewer comments into atomic issues
- Draft response letters for minor or major revision
- Handle editor-only comments and journal compliance requests
- Map conflicts between multiple reviewers
- Respond when an extra experiment is infeasible
- Clarify reviewer misunderstandings without sounding defensive
- Build a revision checklist for coauthors
- Clean up a rough rebuttal draft before submission

## What This Skill Optimizes For

- Reviewer-by-reviewer structure
- Point-by-point traceability
- Clear distinction between completed and planned revisions
- Placeholders for missing page, line, figure, and section details
- Respectful disagreement grounded in evidence
- No invented experiments, citations, manuscript changes, or acceptance claims
- Less AI-like filler and repeated generic gratitude

## Before / After

Before:

```text
Reviewer says the method is unclear and wants another experiment. Please write a response.
```

After:

```markdown
| ID | Source | Comment Summary | Type | Risk | Recommended Action | Response Strategy | Missing Info |
|---|---|---|---|---|---|---|---|
| R1-1 | Reviewer | Method is unclear. | method/detail | Medium | Add a precise explanation of the method. | clarify_existing_text | revised sentence, page/line |
| R1-2 | Reviewer | Additional experiment requested. | experiment/analysis | High | Confirm whether the experiment was performed or explain why it is infeasible. | author_decision_needed | experiment status, rationale |

Response: We agree that the method description should be clearer. We plan to add a concise explanation of [method detail] in Section [section].
Revision to draft: "[proposed sentence]."

For the requested experiment, the response should not state that it was performed unless the result is available. If the experiment is infeasible, add a limitation or future-work statement and explain the constraint.
```

## When Not To Use This Skill

- Do not use it to fabricate reviewer responses for changes that were not made.
- Do not use it to invent references, experiments, statistics, page numbers, or journal instructions.
- Do not paste confidential review material into a public issue or public AI system.
- Do not use it as a substitute for coauthor approval before resubmission.

## Files

```text
review-response-helper-skill/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SKILL.md
├── agents/
│   └── openai.yaml
├── docs/
│   └── references.md
├── scripts/
│   └── validate_examples.py
├── quality-checklist.md
└── examples/
    ├── major-revision/
    ├── minor-revision/
    ├── editor-only-comments/
    ├── multiple-reviewers-conflict/
    ├── unfeasible-extra-experiment/
    ├── reviewer-misunderstanding/
    ├── respectful-disagreement/
    └── messy-review-comments/
```

## Validation

Run the structure and example checks:

```bash
python scripts/validate_examples.py
```

If you are using Codex's skill validator:

```bash
python path/to/quick_validate.py .
```

## Privacy

All examples in this repository are synthetic. Do not publish real reviewer reports, editor letters, unpublished manuscript text, coauthor names, journal submission IDs, confidential decision letters, or private correspondence.

## References

The workflow is based on public guidance from Springer, Elsevier, Frontiers, and Springer Nature journal instructions. See [docs/references.md](docs/references.md).

## Status

Public v0.2. The skill is usable as a focused drafting aid and now includes expanded scenarios, source-derived rules, and an example validation script.
