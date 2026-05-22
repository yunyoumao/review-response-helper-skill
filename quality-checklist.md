# Quality Checklist

Use this before publishing or updating the skill.

## Privacy

- [ ] Examples are fully synthetic.
- [ ] No real reviewer report, editor letter, submission ID, coauthor name, or unpublished manuscript text is included.
- [ ] No private email, local path, phone number, credential, or internal project note is included.

## Review Response Quality

- [ ] Compound comments are split into atomic issues.
- [ ] Each issue has a source, type, risk, action, strategy, and missing-info field.
- [ ] Editor-only comments are handled before reviewer polish.
- [ ] Conflicting reviewer requests are mapped instead of silently resolved.
- [ ] Response drafts distinguish completed changes from proposed, blocked, or author-decision-needed changes.
- [ ] Page, line, section, figure, equation, and citation details are placeholders unless provided.
- [ ] Disagreement responses acknowledge the concern and explain the technical reason.
- [ ] The response does not overpromise new experiments, analyses, or claims.
- [ ] Unfeasible requested work includes a clear rationale and, when appropriate, a limitation or future-work statement.

## AI-Trace Check

- [ ] No assistant preface such as "Here is a professional response letter."
- [ ] No excessive gratitude repeated for every small comment.
- [ ] No vague filler such as "we greatly appreciate this insightful suggestion" without concrete action.
- [ ] No self-proving language about the quality or professionalism of the draft.
- [ ] No claim that the revised manuscript is stronger, clearer, or acceptable without concrete revision evidence.

## Validation

- [ ] `python scripts/validate_examples.py` passes.
- [ ] External `quick_validate.py` passes for the repository directory if that validator is available locally.
- [ ] External `quick_validate.py` passes for the synced local Codex skill if that validator is available locally.
