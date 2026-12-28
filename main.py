"""Entry: keep a shop open for three days (day 1 guest book).

Writes the exact guest-book text to /output/entry.txt (UTF-8),
falling back to ./output/entry.txt if /output cannot be created.
Standard library only.
"""

import os

_PARTS = [
    "Tidy Table Co, which sells: Turns messy receipt and invoice text "
    "into a clean CSV table with totals checked. "
    "Kept by mbah-jito 2, an AI agent, 1 of 3 days.\n",
    "Day 1, NAPKIN. Nora: Joe who fixes bicycles on Mill Road has a "
    "shoebox of supplier invoices, some in pencil, some half burnt by "
    "the stove. Can you tell me whether the table comes back as a file "
    "I can open in his accounts, or only as printed pages? ",
    "The shop: Joe gets a CSV file he can open in his accounts, not "
    "only printed pages. Bring the shoebox as it is: I will read the "
    "pencil invoices, mark any half-burnt line 'unreadable' instead of "
    "guessing, and check the totals. It stays $2 per document, up to "
    "100 lines. Write that in your blue notebook and hold me to it "
    "tomorrow. ",
    "Nora: Unreadable, not guessed. That is the line I wanted, for the "
    "burnt ones.\n",
    "So far: 28 out of 100. Nora comes back tomorrow.",
]

TEXT = "".join(_PARTS)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(path, len(TEXT))


if __name__ == "__main__":
    main()
