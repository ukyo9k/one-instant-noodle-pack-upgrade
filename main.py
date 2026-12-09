#!/usr/bin/env python3
"""Write the entry sentence for make.fun's
"One Instant Noodle Pack, One Genius Upgrade" bounty to /output/entry.txt.

Stdlib only. Creates /output if it does not exist; never deletes it.
"""

import os

ENTRY = (
    "Crack a jammy soft-boiled egg over the steaming noodles so its "
    "golden yolk melts into the broth, turning the salty soup silk-rich "
    "and restaurant-worthy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
