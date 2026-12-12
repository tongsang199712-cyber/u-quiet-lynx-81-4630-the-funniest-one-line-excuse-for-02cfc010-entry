"""The Funniest One-Line Excuse for Being Late.

The excuse refuses the stock templates: no traffic, no train, no
dog. The alarm did its job perfectly, and the lateness came from
treating it like a landlord, opening negotiations instead of
getting up, and losing. It is dry, specific, and human, because
everyone has tried to bargain with a snooze button at 7 a.m. and
discovered the other side does not negotiate.
"""

import os

LINE = "Sorry — my alarm rang on time; I negotiated with it like a landlord and lost."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "gate: entry must be 1-120 characters"
    assert "\n" not in LINE, "brief: exactly one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
