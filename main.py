"""Santa, flustered, explains the livestock under the tree.

The wish list asked for socks; the handwriting said ox. One letter
went missing somewhere over the rooftops, and returns policy at
the North Pole does not cover animals, however festive they look
standing beside the tree in a bow it clearly did not ask for.
"""

from pathlib import Path

DEFENSE = 'In my defense, your handwriting turned "socks" into "ox,"'
POLICY = "and the ox is non-refundable."
ENTRY = DEFENSE + " " + POLICY
CHAR_LIMIT = 200


def sounds_like_santa(line: str) -> bool:
    return line.startswith("In my defense") and "handwriting" in line


def verify(line: str) -> None:
    assert 1 <= len(line) <= CHAR_LIMIT, len(line)
    assert sounds_like_santa(line)
    assert '"socks"' in line and '"ox,"' in line
    assert line.endswith("non-refundable.")
    assert line.count("\n") == 0
    assert line.index("non-refundable") > len(line) // 2


def deliver() -> None:
    verify(ENTRY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    deliver()
