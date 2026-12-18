"""Cold-email subject line formula entry."""

import os

ENTRY = (
    "Formula: [Name], [company]'s [page] leaks [N] [buyers] at [step]: [fix]?\n"
    'Example: "Maya, Northwind\'s pricing page leaks 214 trials at card entry: one-tap checkout?"\n'
    "Lock: send only verified numbers; without one, swap leak for dated trigger—hiring, launch, funding—or don't send."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
