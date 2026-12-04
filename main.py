"""Write one original office-life joke, exactly one sentence, to /output/entry.txt.

The joke: the office printer's "low toner" warning has been on so long
it outlasts every human relationship in the building. Runs with no
network, writes UTF-8 text. The gate needs 1 to 199 characters total.
"""

import os

JOKE = (
    "Our printer's \u201clow toner\u201d warning has been on since 2023, "
    "making it the longest relationship anyone in this office has ever had."
)


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 198:
        raise ValueError("joke must be 1 to 198 characters, got %d" % len(text))
    # Exactly one sentence: one terminator, and it ends the joke.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("joke must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
