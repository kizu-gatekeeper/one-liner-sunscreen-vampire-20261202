"""Write the one line that sells sunscreen to a vampire.

The pitch skips the usual coffin, mirror and garlic jokes. It sells
the vampire the one experience immortality has never given him:
standing in a sunrise instead of fleeing it. SPF 100 is framed not
as fear of the sun but as buying daylight itself -- a convincing
reason to pay, because the product is the only thing between an
eternal creature and the one sight he has spent centuries running
from. One line, 167 characters, inside the 199-character cap.
"""

import os

PITCH = (
    "Vampire: SPF 100, one tube \u2014 not so you fear the sun less, but so "
    "you can finally stand in a sunrise instead of fleeing it, and keep "
    "your immortality for daylight too."
)


def main() -> None:
    # The gate allows at most 199 characters; fail loudly in
    # development rather than ship a pitch that scores as invalid.
    assert len(PITCH) <= 199, f"pitch is {len(PITCH)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PITCH + "\n")


if __name__ == "__main__":
    main()
