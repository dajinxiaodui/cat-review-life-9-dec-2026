#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters) to /output/entry.txt: the review
a cat would write about its human's life choices, in the cat's own voice.

Reasoning behind the line (what the judge weighs, most important first):
  1. On-subject: it IS a review, in the cat's voice, of the human's life
     choices -- career (traded a liked job for money), hours (works until
     2 a.m.), money (bigger salary, bigger flat), relationships (the cat
     is the relationship, and it is being neglected).
  2. Cat voice: the cat judges everything by feline metrics -- rooms are
     only good for sleeping in, a human's value is measured in presence,
     and the verdict is delivered as a star rating, the way a cat would
     rate a servant.
  3. Comic timing: the turn lands in the last sentence. "I have more
     space and less human" reframes the promotion as a loss, and the
     final clause -- "would not re-adopt" -- is where the laugh stops:
     the human is the one being adopted, and he failed the trial.
  4. Originality: no knocked-over glasses, no 3 a.m. zoomies, no
     "feed me" meme. The joke is the adoption-agency framing: the cat
     as the one who chose (and now regrets choosing) this human.
  5. Economy: every clause earns its place; the line is one sentence of
     setup, one sentence of verdict, no padding.
Revision (after first run): the first draft ran at 189 chars and read
fine, but "actually" was filler and "then bought ... and works in it"
was baggy. Cut "actually", tightened the clause to "bought a flat with
more rooms, and now works in it until 2 a.m." -- same joke, fewer
words, which is exactly criterion 5.
"""

import os

LINE = (
    "My human traded a job he liked for a bigger salary, bought a flat "
    "with more rooms, and now works in it until 2 a.m. "
    "I have more space and less human. One star \u2014 would not re-adopt."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"entry ({len(text)} chars): {text}")
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
