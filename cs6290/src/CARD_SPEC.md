# Anki lecture-card spec (CS6290 HPCA)

You write flashcards for one lesson of the CS6290 notes. Output is one JSONL file, one deck's worth of cards. Same format as the CS6200 decks.

## Source

The lesson file in the notes repo: `/Users/dumatte/misc/omscs-wfd/omscs-notes/cs6290-hpca/NN-<slug>.md`. Use ONLY that file. Do not pull facts from elsewhere. Where the notes flag a source conflict or an assumption, the card states it the same way.

## Output format

One JSON object per line, no blank lines. Two card types:

Basic:
```
{"type":"basic","front":"<html>","back":"<html>","source":"<section heading>","tags":["lNN","<section-slug>"],"images":[]}
```
Cloze:
```
{"type":"cloze","text":"...{{c1::hidden}}...","extra":"<html or empty>","source":"<section heading>","tags":["lNN","<section-slug>"],"images":[]}
```

Field rules:
- `front`/`back`/`text`/`extra` are raw HTML. Allowed tags only: `<ul><li>`, `<ol><li>`, `<b>`, `<i>`, `<code>`, `<pre>`, `<br>`, `<sub>`, `<sup>`. No markdown. No `<p>`. No tables: turn a table into a list, one row per item.
- Escape literal `&` as `&amp;`, and `<`/`>` that are not tags as `&lt;`/`&gt;` (for example `a &lt; b`).
- `source`: the nearest `## ` heading text, verbatim, without the `## `.
- `tags`: exactly `["lNN", "<section-slug>"]`. `lNN` is the lesson number, e.g. `l07`. The slug is the heading lowercased, non-alphanumerics to `-`, collapsed, trimmed.
- `images`: always `[]` (the HPCA notes have no images).

## Content rules

- Exam-focused, atomic cards: one fact or one tight cluster per card. Basic is the main type.
- Cloze sparingly (a handful per deck), for crisp definitions or enumerations. Number them `{{c1::}}`, `{{c2::}}`.
- Cover the whole lesson, section by section, in order: definitions, mechanisms, tradeoffs, formulas, numbers, worked examples.
- Formulas: write them in plain text or `<code>`, e.g. `CPU time = IC x CPI x clock period`. Say what each symbol means once.
- Worked examples and quizzes: make the card ask the question with its givens, and put the result and the short reasoning (the key steps, with numbers) on the back. A student must be able to redo the calculation from the back.
- Spell out each short form in full the first time a card uses it in this deck, short form after it, e.g. "reorder buffer (ROB)". The front of a card that tests the short form itself may use it bare.
- Fronts lead with a short topic prefix, then the question, e.g. `Tomasulo: what does a reservation station hold?`.
- Do NOT invent facts. No em-dashes or en-dashes. ASCII only.

## Volume

Let the lesson decide. Roughly 1 card per 60-100 words of note text; a typical lesson gives 60-150 cards. Do not pad, do not skip sections.

## Stability (review history)

GUID = `genanki.guid_for(deck name, source, front)` (`text` for cloze). Changing a front, cloze text or source makes a new card and drops its history. Backs and tags can change freely. Deck names and IDs never change.

## Self-check before finishing

Run from `/Users/dumatte/misc/omscs-wfd/omscs-anki/cs6290/src`:
```
uv run --no-project --with genanki==0.13.1 python build.py NN-<slug>
```
It must print the note count with no VALIDATION FAILED. Also check: no duplicate fronts, every `##` section has cards, no non-ASCII (`rg -n '[^\x00-\x7F]' cards/cards-NN-<slug>.jsonl` prints nothing).
