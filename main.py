import os

ENTRY = (
    "[Subject] mid-action, lived-in room, doorway side-light, dust "
    "motes, chipped enamel mug in foreground\n"
    "Chipped enamel mug"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
