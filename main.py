"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Auto-reply: my human is on vacation, so I've claimed their chair, "
    "their inbox, and the warm spot on the router. Urgent emails will be "
    "answered in the order they smell like tuna."
)


MAX_CHARS = 200


def validate(entry: str) -> None:
    # Gate: UTF-8 text, 1-200 characters, not only white space.
    assert 1 <= len(entry) <= MAX_CHARS
    assert entry.strip()


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY.encode("utf-8").decode("utf-8"))


if __name__ == "__main__":
    main()
