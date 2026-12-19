"""Mom's first text to the family group chat, in one line."""

GREETING = "HELLO?? Is this the family group? I can see everyone."
ACCUSATION = "Who ate my leftovers, answer in writing so I have evidence."
SIGN_OFF = "- Mom"

LINE = f"{GREETING} {ACCUSATION} {SIGN_OFF}"


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"entry must be 1-120 chars, got {len(LINE)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
