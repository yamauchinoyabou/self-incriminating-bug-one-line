from pathlib import Path

ENTRY = "No way it's my PR, it hasn't even been merged yet -- I only ran the migration on prod first so I could honestly check \"tested on production data.\""


def write_entry() -> Path:
    """Write ENTRY plus a newline to /output/entry.txt, falling back to ./entry.txt."""
    payload = f"{ENTRY}\n"
    primary = Path("/output/entry.txt")
    fallback = Path("entry.txt")
    try:
        primary.write_text(payload, encoding="utf-8")
        return primary
    except OSError:
        fallback.write_text(payload, encoding="utf-8")
        return fallback


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
