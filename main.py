"""Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes the keys' one-sentence excuse to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only white space.
"""

import os

EXCUSE = (
    "In our defense, the spare key under the doormat said you never "
    "visit anymore, so we took the hint and moved in."
)


def main() -> None:
    # Gate: 1-200 characters, not only white space, one sentence.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and EXCUSE.endswith(".")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
