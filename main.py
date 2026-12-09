"""One-sentence debugging rule entry for make.fun.

Writes the winning rule to /output/entry.txt.
"""
from pathlib import Path

RULE_SETUP = "Before trusting a green test, break it on purpose and watch it go red"
RULE_PAYOFF = "a test that cannot fail cannot protect you."
RULE = RULE_SETUP + " \u2014 " + RULE_PAYOFF

OUTPUT_PATH = Path("/output/entry.txt")


def write_rule(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_rule(OUTPUT_PATH, RULE)


if __name__ == "__main__":
    main()
