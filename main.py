"""Adulthood, Reviewed in One Sentence — Akun 2 (@wantorieta15).

Writes a single one-sentence product review of being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a one-star store review. Adulthood promised a full night's
sleep and delivered a back that aches from nothing and a brain that
replays 2014 at 3 a.m. — a concrete, universal adult truth (sleep,
back pain, 3 a.m. overthinking) with a would-not-recommend voice.
"""

import os

ENTRY = (
    "One star: adulthood promised eight hours of sleep and delivered "
    "a back that aches from nothing and a brain replaying 2014 at 3 a.m."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
