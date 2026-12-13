from pathlib import Path

SETUP = "Your good shirt is on the radiator;"
PUNCHLINE = "I ironed it badly, but with great confidence."
NOTE = " ".join((SETUP, PUNCHLINE))


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
