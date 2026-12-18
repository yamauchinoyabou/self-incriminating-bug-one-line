"""One-line entry: a self-incriminating bug confession."""

from pathlib import Path

LINE = (
    "No way it's my PR, it hasn't even been merged yet -- I only ran the "
    'migration on prod first so I could honestly check "tested on '
    'production data."'
)


def write_entry() -> None:
    for candidate in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
