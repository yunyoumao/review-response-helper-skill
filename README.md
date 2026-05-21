# Review Response Helper Skill

A practical ChatGPT Skill for turning reviewer, editor, or advisor comments into structured response letters and revision plans.

This skill is designed for researchers who need to handle peer-review feedback without inventing manuscript changes, page numbers, experiments, or claims.

## Use Cases

- Parse messy reviewer comments into atomic issues
- Draft response letters for major or minor revision
- Build a revision checklist from editor and reviewer feedback
- Separate accepted changes, respectful disagreements, and unresolved risks
- Clean up a rough rebuttal draft before submission

## What This Skill Optimizes For

- Reviewer-by-reviewer structure
- Specific response strategy for each comment
- Clear distinction between completed and planned revisions
- Placeholders for missing page, line, figure, and section details
- Calm disagreement without sounding defensive
- No invented experiments, citations, manuscript changes, or acceptance claims

## Example

Input:

```text
Reviewer 1 says the control input is not clearly defined and asks whether the stability margin changes under another operating condition.
I want a response and revision plan, but I have not run the extra operating-condition analysis yet.
```

Output:

```markdown
| ID | Source | Comment Summary | Type | Risk | Recommended Action | Response Strategy | Missing Info |
|---|---|---|---|---|---|---|---|
| R1-1 | Reviewer 1 | Control input is not clearly defined. | method/detail | Medium | Add a precise definition in the model or controller section. | clarify_existing_text | page/line |
| R1-2 | Reviewer 1 | Stability margin under another operating condition is unclear. | experiment/analysis | High | Decide whether to run the analysis or state scope clearly. | author_decision_needed | operating condition, result |

Response draft:

Response: Thank you for pointing this out. We agree that the definition of the control input should be clearer. We have revised Section [x], lines [y-z], to define [control input] explicitly.

Revision: [insert revised sentence].

For the additional operating condition, we have not completed the analysis yet. If included, the response should be updated with the actual result and location in the manuscript.
```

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
├── quality-checklist.md
└── examples/
    ├── major-revision/
    ├── respectful-disagreement/
    └── messy-review-comments/
```

## Privacy

All examples in this repository are synthetic. Do not publish real reviewer reports, editor letters, unpublished manuscript text, coauthor names, journal submission IDs, or confidential decision letters.

## Status

Public v0.1. The skill is usable as a focused drafting aid and will be improved with more synthetic review scenarios.
