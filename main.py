"""Phone dies at 1%: print the joke, then save it."""
import os

ENTRY = (
    "My phone at 1% lasts longer than my motivation at 100%, "
    "and both die the moment I need directions."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
