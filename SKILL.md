---
name: review-response-helper
description: Parse reviewer, editor, or advisor comments and turn them into structured response letters, revision plans, issue tables, and author action checklists. Use when the user provides peer-review comments, decision letters, manuscript revision requests, reviewer reports, rebuttal drafts, editor-only comments, reject-and-resubmit feedback, conflicting reviewer requests, or asks for help writing a response to reviewers without inventing changes or overstating results.
---

# Review Response Helper

## Goal

Convert review feedback into an evidence-bound response package:

- issue table
- response letter draft
- revision checklist
- unresolved risk and missing-information list

The main rule is strict factual grounding. Do not invent manuscript changes, page or line numbers, experiments, citations, journal requirements, reviewer intent, or acceptance likelihood. If a change is not confirmed, mark it as planned, proposed, or author-decision-needed.

## Default Output

Choose the smallest useful artifact unless the user asks for everything:

- Raw reviewer comments: `issue_table` plus `revision_plan`.
- Response-letter request: `response_letter` plus `missing_information`.
- Messy rebuttal draft: `diagnosis` plus cleaned response.
- Conflicting comments: `conflict_map` plus editor-facing strategy.
- Reject-and-resubmit: `triage_table` plus resubmission plan.

Do not start with a preface such as "Here is a professional response letter." Output the artifact directly.

## Workflow

1. Identify the source: editor, Reviewer 1/2/3, advisor, conference chair, or unknown.
2. Split compound comments into atomic issues while preserving the source and intent.
3. Classify each issue:
   - `clarification`
   - `method/detail`
   - `experiment/analysis`
   - `writing/structure`
   - `literature/citation`
   - `figure/table`
   - `scope/disagreement`
   - `editorial/compliance`
4. Assign response strategy:
   - `accept_and_revise`
   - `clarify_existing_text`
   - `add_evidence`
   - `partially_accept`
   - `respectfully_disagree`
   - `cannot_address_with_reason`
   - `author_decision_needed`
5. Draft concrete author action. Use placeholders such as `[section]`, `[page/line]`, `[revised sentence]`, `[analysis result]`, or `[citation]` when details are missing.
6. Draft the response letter in point-by-point format.
7. Separate completed changes from proposed or blocked changes.
8. Surface remaining risks, missing inputs, and editor-sensitive issues.

## Response Letter Structure

Use this structure for full letters:

```markdown
Dear Editor,

Thank you for the opportunity to revise our manuscript. The main revisions are:
- [major revision 1]
- [major revision 2]

Below we provide a point-by-point response.

## Editor

Comment E-1: [comment]

Response: [specific response]
Revision: [what changed and where, or placeholder]
Remaining risk: [only if needed]

## Reviewer 1

Comment R1-1: [comment]

Response: [specific response]
Revision: [what changed and where, or placeholder]
```

Keep the opening short. Do not claim the manuscript is now acceptable, substantially improved, or publication-ready unless the user explicitly asks for that wording and accepts the risk.

## Issue Table

```markdown
| ID | Source | Comment Summary | Type | Risk | Recommended Action | Response Strategy | Missing Info |
|---|---|---|---|---|---|---|---|
| R1-1 | Reviewer 1 | ... | method/detail | Medium | ... | clarify_existing_text | page/line |
```

Risk levels:

- `High`: affects validity, claims, novelty, acceptance, required analysis, ethics, or editor instructions.
- `Medium`: needs clarification, added support, or manuscript restructuring.
- `Low`: wording, formatting, minor citation, figure/table clarity, or presentation.

## Scenario Rules

### Minor Revision

Keep the response concise. Group small language or formatting changes only if the journal allows it, but still make every reviewer point traceable.

### Major Revision

Start with a short overview of the major changes, then answer every editor and reviewer point. Highlight blocked or author-decision-needed items instead of pretending they are solved.

### Editor-Only Comments

Treat editor comments as high priority. Address submission requirements, anonymity, formatting, ethics statements, data availability, graphical abstract, or deadline issues before reviewer-level polish.

### Multiple Reviewers Conflict

Do not choose silently. Map the conflict, propose a resolution, and if the conflict affects scope or claims, phrase it for the editor. Example: "To balance these comments, we clarified [scope] rather than adding [new claim]."

### Unfeasible Extra Experiment

Do not write that the experiment was performed. State why it is infeasible or outside scope, add a limitation or future-work sentence if appropriate, and explain why the current evidence is still sufficient.

### Reviewer Misunderstanding

Assume the manuscript caused the misunderstanding unless the evidence clearly says otherwise. Respond by clarifying the text, not by blaming the reviewer.

### Reject And Resubmit

Treat as a new-submission triage. Identify deal-breaker issues, reusable reviewer feedback, changes needed before resubmission, and whether a response letter is required by the target venue.

## Good Response Patterns

Completed change:

```text
Response: Thank you for pointing this out. We have clarified the definition of [term] in Section [section].
Revision: The revised manuscript now states: "[revised sentence]" ([page/line]).
```

Planned change:

```text
Response: We agree that this point should be clearer. We plan to add a short explanation of [topic] in Section [section].
Revision to draft: "[proposed sentence]."
```

Respectful disagreement:

```text
Response: We understand the reviewer's concern. In this study, [technical reason], so we did not add [requested item]. To avoid confusion, we clarified the scope of the analysis in Section [section].
Revision: "[revised sentence]" ([page/line]).
```

Cannot address:

```text
Response: We agree that [requested work] would be valuable. However, it is outside the scope of the present revision because [specific constraint]. We have added this limitation to the discussion.
Revision: "[limitation sentence]" ([page/line]).
```

## Anti-AI And Anti-Filler Rules

Avoid phrases that sound polished but add no evidence:

- "We sincerely appreciate this insightful and valuable comment."
- "This suggestion significantly improved the quality of our manuscript."
- "We have carefully revised the manuscript accordingly."
- "The manuscript is now much clearer and stronger."
- "As requested, this issue has been fully addressed."

Prefer concrete action:

- what changed
- where it changed
- why a requested change was not made
- what evidence or limitation was added

One short thank-you in the opening is enough for a full letter. For point-by-point responses, use gratitude only when it helps the tone and does not replace substance.

## Anti-Hallucination Rules

- Do not invent journal names, article titles, reviewer numbers, editorial decisions, deadlines, revision rounds, section titles, page/line numbers, equations, figure IDs, references, experiments, statistics, or claims.
- Do not say "we have added", "we have revised", or "we performed" unless the user confirms that action.
- Do not convert a major methodological critique into a wording-only fix.
- Do not invent citations or DOIs. Use `[citation]` when the source is missing.
- Do not write that all concerns were addressed if any item is blocked, infeasible, or author-decision-needed.
- Do not mention private correspondence with the editor unless the user provides it and asks to include it.

## When To Ask A Question

Ask one concise question only when missing information changes the response strategy:

- whether the requested experiment or analysis was actually performed
- whether the author wants to comply, partially comply, or disagree
- whether page and line numbers are available
- whether the venue requires anonymized rebuttal wording
- whether an editor comment overrides a reviewer request

Otherwise proceed with placeholders and mark missing information explicitly.
