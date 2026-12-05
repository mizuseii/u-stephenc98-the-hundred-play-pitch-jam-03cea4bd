#!/usr/bin/env python3
"""The Dragon's Accountant — make.fun entry.

Writes one four-line game pitch to /output/entry.txt: a dragon's-hoard
auditor whose miscounts wake the dragon. Replay comes from seeded cursed
artifacts, a temper that carries across runs, and the missed coin that
waits in the pile. Deterministic: no network, no randomness, no time
dependence — the same bytes on every run.
"""

PITCH = (
    "Name: The Dragon's Accountant\n"
    "Hook: You audit a sleeping dragon's hoard, and every coin you miscount wakes it a little more.\n"
    "Core loop: In the first thirty seconds you open the ledger, weigh a pile of cursed gold, and flag the first fake coin before the dragon snores.\n"
    "Why replay: Every hoard is seeded from 200 cursed artifacts whose curses combine differently, the dragon's temper carries over between runs, and the one coin you missed last time is still in the pile waiting for you."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
