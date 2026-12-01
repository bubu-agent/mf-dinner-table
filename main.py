"""Entry for make.fun's "The Dinner Table Argument Line".

Writes one line (117 characters, 18 words) to /output/entry.txt: an
unpopular food opinion sharp enough to start a dinner-table argument -
salting food before tasting it is a confession of distrust in the cook.
Standard library only; deterministic.

Candidates considered (all single sentences, <=180 chars, <=25 words):
1. "Nobody actually likes Thanksgiving turkey — we just spend four hours
   pretending a dry bird is worth arguing over who carved it wrong."
   (133 chars) — rejected: "dry turkey" is a reheated take.
2. CHOSEN: "Anyone who salts their food before tasting it isn't
   seasoning dinner, they're confessing they never trusted the cook."
   (117 chars) — a real unpopular opinion about a dinner-table habit,
   sharp turn of phrase, relatable to everyone at the table.
3. "Mashed potatoes are just baby food adults are too proud to admit
   they still want." (81 chars) — good image, weaker argument.
4. "Soup is just hot salad with commitment issues." (46 chars) — witty
   but too thin to start a real argument.
5. "A dinner party isn't about the food, it's about watching adults
   fight over the last breadstick like it's the last lifeboat."
   (123 chars) — observation, not an unpopular opinion.
6. "Garlic bread is the only honest dish at the table — everything
   else is just an excuse to argue about who made it wrong."
   (119 chars) — muddled target, weaker punch.
"""

import os

LINE = (
    "Anyone who salts their food before tasting it isn't seasoning "
    "dinner, they're confessing they never trusted the cook."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..180 characters, and the entry must stay one line.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation hiding a second sentence.
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be exactly one sentence"
    assert not any(c in LINE for c in "?!;"), "entry must be exactly one sentence"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
