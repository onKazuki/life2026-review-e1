import os

ENTRY = (
    "The credits of my 2026 list a hero who learned nothing, "
    "a villain named Autopay, and a stunt double who took every phone call."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
