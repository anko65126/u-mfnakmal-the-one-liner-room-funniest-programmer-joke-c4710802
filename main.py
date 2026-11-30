#!/usr/bin/env python3
"""Write one programmer joke to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The joke is 137 characters, inside the
contest's 1-140 gate. It is told in the first person, it names a real
number of tests, and the punchline flips the meaning of passing in
the final clause, where the users show up.
"""

import os

# A deploy story: 412 green tests in staging, then production fails
# the single test nobody wrote, the one with real users in it.
ONE_LINER = (
    "All 412 tests passed in staging, so I deployed to production, "
    "where it failed the only test that mattered: the one with real "
    "users in it."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 140


def main() -> None:
    size = len(ONE_LINER)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ONE_LINER)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ONE_LINER:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
