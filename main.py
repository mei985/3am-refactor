#!/usr/bin/env python3
"""Write a 3 A.M. refactor commit message in one line."""

import os

COMMIT_MESSAGE = (
    "3am refactor: renamed everything, touched 14 files that had "
    "nothing to do with it, tests pass, future me will regret this."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(COMMIT_MESSAGE + "\n")


if __name__ == "__main__":
    main()
