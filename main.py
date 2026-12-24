"""Santa's excuse for delivering the wrong gift, in one line.

Gate self-checks: single English line, Santa speaking, misread
handwriting causality, deadpan non-refundable close.
"""
from pathlib import Path

# R3 champion confirmed, final. Handwriting (cause) | socks into ox (the wrong
# gift, absurdly alive) | non-refundable (Santa's deadpan closing rule).
LINE = (
    'In my defense, your handwriting turned "socks" into "ox," '
    "and the ox is non-refundable."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    for required in ("handwriting", "socks", "ox", "non-refundable"):
        assert required in line, required
    assert line.index("non-refundable") > len(line) // 2


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
