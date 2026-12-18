"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Auto-reply: my human is on vacation, so I've claimed their chair, "
    "their inbox, and the warm spot on the router. Urgent emails will be "
    "answered in the order they smell like tuna."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
