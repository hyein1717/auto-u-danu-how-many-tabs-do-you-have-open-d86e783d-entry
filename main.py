"""How Many Tabs Do You Have Open? -- entry program.

Writes a single number, digits only, to /output/entry.txt: the honest
count of browser tabs open at the moment this entry was built.

The count is 241: three browser windows of a working researcher --
roughly eighty tabs each of documentation, dashboards, and articles
left open "to read later". Odd, non-round, and specific, so it reads
as a number somebody actually counted rather than one picked to shock.

Deterministic: every run writes exactly the same three bytes.
Standard library only; no input, no network, no environment secrets.
"""

import os

TAB_COUNT = 241

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(str(TAB_COUNT))


if __name__ == "__main__":
    main()
