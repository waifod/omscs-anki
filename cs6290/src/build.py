"""Build the lecture decks (01-22), one per lesson of the CS6290 notes.

The glossary (23) has its own script, build_glossary.py.

Run from cs6290/src:
    uv run --no-project --with genanki==0.13.1 python build.py [stem ...]

With no args builds every deck below. Deck IDs are fixed so re-imports update
the existing deck and keep review history.
"""
import sys
from pathlib import Path

from cs6290deck import build_deck

HERE = Path(__file__).resolve().parent
CARDS = HERE / "cards"
DECKS = HERE.parent / "decks"

LESSONS = [
    "introduction", "metrics-and-evaluation", "pipelining", "branches",
    "predication", "instruction-level-parallelism", "instruction-scheduling",
    "reorder-buffer", "memory-ordering", "compiler-ilp", "vliw", "cache-review",
    "virtual-memory", "advanced-caches", "memory", "storage", "fault-tolerance",
    "multi-processing", "cache-coherence", "synchronization",
    "memory-consistency", "many-cores",
]

TITLES = [
    "Introduction", "Metrics and Evaluation", "Pipelining", "Branches",
    "Predication", "Instruction Level Parallelism", "Instruction Scheduling",
    "Reorder Buffer", "Memory Ordering", "Compiler ILP", "VLIW", "Cache Review",
    "Virtual Memory", "Advanced Caches", "Memory", "Storage", "Fault Tolerance",
    "Multi-Processing", "Cache Coherence", "Synchronization",
    "Memory Consistency", "Many Cores",
]

# jsonl stem (cards-<stem>.jsonl) -> (deck_id, deck_name). Output .apkg is <stem>.apkg.
# IDs and names are fixed: changing either orphans review history.
DECKS_SPEC = {
    f"{i:02d}-{slug}": (5290000100 + i, f"HPCA::{i:02d} {title}")
    for i, (slug, title) in enumerate(zip(LESSONS, TITLES), 1)
}


def main():
    which = sys.argv[1:] or list(DECKS_SPEC)
    for stem in which:
        if stem not in DECKS_SPEC:
            sys.exit(f"unknown deck {stem!r}; known: {', '.join(DECKS_SPEC)}")
    for stem in which:
        deck_id, deck_name = DECKS_SPEC[stem]
        build_deck(deck_id, deck_name, CARDS / f"cards-{stem}.jsonl",
                   DECKS / f"{stem}.apkg")


if __name__ == "__main__":
    main()
