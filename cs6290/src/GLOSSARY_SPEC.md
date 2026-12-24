# Glossary spec (CS6290 HPCA)

The glossary deck (23) is built from `glossary/glossary.md`: one `## Lnn <Lesson title>` section per lesson (L01 to L22), each with `### Term` entries. Per-lesson drafts live in `glossary/parts/NN.md` and are merged into `glossary.md`.

## Source of truth

Use ONLY the lesson file `/Users/dumatte/misc/omscs-wfd/omscs-notes/cs6290-hpca/NN-<slug>.md`. Do not pull facts from elsewhere.

## Section heading

Exactly one line: `## Lnn <Lesson title>`, e.g. `## L07 Instruction Scheduling`. It must match `^## L\d\d\b`.

## Entries

- One `### Term` per concept the lesson explains. A short form goes in parentheses: `### Reorder buffer (ROB)`.
- Alphabetical within the section, case-insensitive.
- Definition first, as one or more plain paragraph lines (no leading `-`). Then an optional list. Never a paragraph after a list in the same entry.
- Lists: top-level `- text`, sub-items `  - text` (exactly two spaces). No deeper nesting, no tabs.
- Useful item labels: `- Formula: ...`, `- Example: ...`, `- Contrast: <opposing term and how it differs>`. A leading `Label:` is bolded on the card.
- `` `code` `` and `**bold**` are allowed.

## Merged glossary rules

- Each concept has one home entry, in the first lesson that explains it. Later lessons add to it as items prefixed with their label, e.g. `- (L14) ...`.
- The home entry ends with `- Also in: L08, L09.` when other lessons discuss it. It is always the last item.
- A later lesson's own heading for a concept defined elsewhere becomes a stub: a single line `See <term> (Lnn).` A stub makes no card.

## Card form

Front `Define: <Term> (Lnn)`; back = paragraphs joined by `<br><br>`, then the items as one `<ul>`. GUID = `genanki.guid_for("hpca-glossary", "<lnn>-<slug of term>")`: renaming a term or moving it to another lesson makes a new card.

## Style

No em-dashes, en-dashes, exclamation points or emoji. ASCII only. Plain, precise prose. Define the term; do not address the reader. About 20-45 terms per lesson; let the lesson decide.
