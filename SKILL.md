---
name: review-response-helper
description: Parse reviewer, editor, or advisor comments and turn them into structured response letters, revision plans, issue tables, and author action checklists. Use when the user provides peer-review comments, decision letters, manuscript revision requests, reviewer reports, rebuttal drafts, or asks for help writing a response to reviewers without inventing changes or overstating results.
---

# Review Response Helper

## Goal

Help authors convert review feedback into a clear, respectful, evidence-bound response package:

- issue table
- response letter draft
- revision checklist
- unresolved-risk list

Do not invent manuscript changes, new results, page numbers, experiments, editor instructions, or reviewer intent. If the user has not provided the revised text or exact change, mark it as a planned or placeholder change.

## Default Output

Choose the smallest useful output unless the user asks for everything:

- For raw reviewer comments: output `issue_table` plus `revision_plan`.
- For response-letter requests: output `response_letter` plus any missing-information notes.
- For messy drafts: output `diagnosis` plus a cleaned response draft.

Do not start with self-praise or meta language such as "Here is a professional response letter." Go directly to the requested artifact.

## Workflow

1. Identify review source: editor, Reviewer 1/2/3, advisor, conference chair, or unknown.
2. Split compound comments into atomic issues. Keep the reviewer label and original intent.
3. Classify each issue:
   - `clarification`
   - `method/detail`
   - `experiment/analysis`
   - `writing/structure`
   - `literature/citation`
   - `figure/table`
   - `scope/disagreement`
4. Assign response strategy:
   - `accept_and_revise`
   - `clarify_existing_text`
   - `add_evidence`
   - `partially_accept`
   - `respectfully_disagree`
   - `cannot_address_with_reason`
5. Draft concrete author action. If evidence is missing, use placeholders such as `[page/line]`, `[new sentence]`, or `[analysis result]`.
6. Draft the response letter in a calm, specific tone.
7. Separate completed changes from planned changes. Do not write "we have added" unless the user confirms the change exists.
8. Surface remaining risks and missing inputs.

## Response Letter Rules

- Start with a short global thank-you only when drafting a full letter.
- Use reviewer-by-reviewer sections.
- Quote or summarize each comment briefly before responding.
- Use "Response:" and "Revision:" labels for clarity.
- Keep gratitude concise. Avoid exaggerated humility.
- For accepted changes, state what changed and where.
- For disagreements, acknowledge the concern, explain the technical reason, and state whether the manuscript was clarified.
- For missing page/line numbers, use placeholders instead of inventing them.
- Preserve uncertainty. Do not turn weak evidence into a strong claim.

## Good Response Patterns

Accepted change:

```text
Response: Thank you for pointing this out. We have clarified the definition of the control input in Section [x], lines [y-z].
Revision: The revised manuscript now states: "[insert revised sentence]."
```

Planned change:

```text
Response: We agree that this point needs to be clearer. We plan to add a short explanation of [topic] in Section [x].
Revision to draft: [insert proposed sentence].
```

Respectful disagreement:

```text
Response: We understand the reviewer's concern. In this study, [reason], so we did not add [requested item]. To avoid confusion, we clarified the scope of the analysis in Section [x].
Revision: [insert revised sentence].
```

Cannot address:

```text
Response: We agree that [requested work] would be valuable. However, it is outside the scope of the present revision because [specific constraint]. We have added this limitation to the discussion.
Revision: [insert limitation sentence].
```

## Issue Table Format

Use this table for raw or messy feedback:

```markdown
| ID | Source | Comment Summary | Type | Risk | Recommended Action | Response Strategy | Missing Info |
|---|---|---|---|---|---|---|---|
| R1-1 | Reviewer 1 | ... | method/detail | Medium | ... | clarify_existing_text | page/line |
```

Risk levels:

- `High`: may affect acceptance, claims, validity, novelty, or required analysis.
- `Medium`: needs clarification or added support.
- `Low`: wording, formatting, minor citation, or presentation.

## Revision Checklist Format

```markdown
| Status | Task | Related Comment | Owner | Evidence Needed | Draft Response Ready |
|---|---|---|---|---|---|
| Todo | Add definition of ... | R1-1 | Author | revised sentence + page/line | Yes |
```

Status values: `Todo`, `In progress`, `Done`, `Blocked`, `Author decision needed`.

## Anti-Hallucination Rules

- Do not invent journal names, reviewer numbers, section titles, page/line numbers, equations, figure IDs, references, experiments, statistics, or claims.
- Do not say a revision was made if only a proposed change is available.
- Do not convert reviewer criticism into an easier issue.
- Do not hide a major methodological problem under wording changes.
- Do not overuse generic phrases such as "we sincerely appreciate this insightful comment."
- Do not add citations unless the user provides them or asks for a citation search.

## When To Ask A Question

Ask one concise question only when the missing information changes the response strategy, such as:

- whether the requested experiment was actually performed
- whether the author wants to disagree or comply
- whether page and line numbers are available
- whether the target venue requires a specific response format

Otherwise proceed with placeholders.
