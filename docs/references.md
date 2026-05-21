# References And Design Notes

This skill turns public peer-review response guidance into a compact response workflow. The goal is not to mimic one publisher's template, but to preserve common expectations across publishers: answer every point, make revisions traceable, stay professional, and do not overclaim.

## Source Bank

- [Springer: Revising and responding](https://www.springer.com/de/authors-editors/authorandreviewertutorials/submitting-to-a-journal-and-peer-review/revising-and-responding/10285584)
- [Elsevier Researcher Academy: How to respond to reviewers' comments](https://researcheracademy.elsevier.com/navigating-peer-review/going-peer-review/respond-reviewers-comments)
- [Elsevier: How to respond to reviewer comments - the CALM way](https://www.elsevier.com/en-gb/connect/how-to-respond-to-reviewer-comments-the-calm-way)
- [Frontiers: How to respond to reviewers' comments](https://www.frontiersin.org/for-authors/submitting-research/how-to-respond-reviewer-comments)
- [Humanities and Social Sciences Communications: submission instructions](https://www.nature.com/palcomms/author-instructions/submission-instructions)

## Rules Derived From The Sources

- The response document should be point-by-point and should address editor and reviewer comments, not just the easiest items.
- The author should distinguish reviewer/editor comments from author responses.
- A response should describe the major revisions, then answer specific comments.
- If a requested experiment or analysis is not performed, the response should explain why with a scientific rationale.
- Polite disagreement is acceptable when it is evidence-based and constructive.
- Revised text should be easy for editors and reviewers to locate through page, line, section, tracked changes, or quoted revised text when available.
- If page or line numbers are unavailable, use placeholders instead of inventing them.
- Editor comments and journal instructions can override reviewer-level preferences and should be handled early.
- Response quality depends on traceability and specificity, not on repeated gratitude.

## Implementation Notes

- The skill treats review response writing as a triage and evidence-management task.
- It separates completed revisions from proposed or blocked revisions.
- It flags high-risk issues such as missing experiments, overclaimed conclusions, reviewer conflicts, and editor-only compliance requirements.
- It avoids AI-like filler by preferring concrete revision evidence over generic appreciation.
- It uses synthetic examples only; real reviewer reports and unpublished manuscript excerpts should not be committed.
