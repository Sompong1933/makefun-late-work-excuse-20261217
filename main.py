"""Print one funny excuse for being late to work."""

import os

MESSAGE = (
    "My bus stopped for a duck family crossing, then the driver gave "
    "them a full safety briefing."
)


def main() -> None:
    print(MESSAGE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
