"""Sorry. Sorry. Sorry. — Cron Job Confessions: a 140-character one-line excuse."""
from pathlib import Path

ENTRY = (
    "I meant 0 0 1 * *, typed * * * * *: by 03:14 I'd paid my landlord "
    "$900 rent 194 times; my apology's on that cron too. "
    "Sorry. Sorry. Sorry."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= 140
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
