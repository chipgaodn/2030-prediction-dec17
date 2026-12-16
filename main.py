"""The Funniest 2030 Prediction in One Line.

Writes one short line to /output/entry.txt: a funny, realistic
one-line prediction about the world in 2030. Gate: UTF-8, 1 to 160
characters, wholesome enough for all ages. Deterministic: the same
line on every run.

The joke: by 2030 everything will want its own account, password and
profile photo, and the family member least confused by any of it will
be Grandma, who has already enrolled the dog. The hardest technical
support problem of the decade will not be the technology; it will be
talking her out of a login for a creature who cannot type.
"""

import os

# Tightened after a read-aloud pass: "still" and the closing "again"
# turn a one-off gag into a running family ritual, and dropping "and
# password" lands the punch on the last word instead of trailing off.
LINE = (
    "In 2030, the hardest part of family video calls will still be "
    "convincing Grandma the dog doesn't need his own login. Again."
)


def main():
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
