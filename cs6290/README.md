# CS 6290 (HPCA) Anki decks

Flashcards for Georgia Tech's CS 6290, High Performance Computer Architecture. One deck per lesson (01-22) and one glossary (23). In Anki they appear under one top-level deck, `HPCA::`.

The cards are derived from the CS 6290 notes in [waifod/omscs-notes](https://github.com/waifod/omscs-notes) (`cs6290-hpca/`), which were checked against the lectures. Those notes are licensed CC BY-NC-SA 4.0, and so are these cards.

## Decks

| # | Deck | Covers |
|---|---|---|
| 01-22 | `HPCA::NN <Lesson>` | one lesson each, from Introduction to Many Cores |
| 23 | `HPCA::23 Glossary` | one "Define: Term (Lnn)" card per term, all lessons |

Card counts are printed by the build scripts. Each card shows a Source line: the lesson's `##` section heading (lecture decks) or the lesson title (glossary). Tags are the lesson tag (`l01`..`l22`) plus the section slug, or `glossary`.

## Layout

```
cs6290/
  decks/                   # the built .apkg files (import these)
  src/
    cs6290deck.py          # shared genanki models (HPCA Basic / HPCA Cloze), validation, packaging
    build.py               # builds the lecture decks (01-22)
    build_glossary.py      # builds the glossary (23) from glossary/glossary.md
    check_decks.py         # reports which built decks differ in content from the committed ones
    CARD_SPEC.md           # authoring rules for the lecture card JSONL
    GLOSSARY_SPEC.md       # authoring rules for the glossary markdown
    cards/                 # one card JSONL per lecture deck
    glossary/glossary.md   # the merged glossary; glossary/parts/ holds the per-lesson drafts it came from
```

## Building

Run from `src/` with [uv](https://docs.astral.sh/uv/). Each script writes its `.apkg` into `../decks/`:

```
cd src
uv run --no-project --with genanki==0.13.1 python build.py
uv run --no-project --with genanki==0.13.1 python build_glossary.py
```

`build.py` takes deck stems as arguments to build a subset, e.g. `build.py 07-instruction-scheduling`.

genanki embeds timestamps, so every rebuild changes every `.apkg`. After rebuilding, run `uv run --no-project python check_decks.py` and restore the decks it reports `SAME` with `git checkout -- ../decks/<deck>.apkg`, so a commit holds only decks that really changed.

## Keeping review history

Deck IDs and names are fixed in the build scripts. A lecture card's note GUID comes from its deck name, `source` and front (cloze: text); a glossary card's from its lesson and term heading. Changing any of these makes the card arrive as a new card, without its review history. Backs, tags and glossary definitions can change freely.
