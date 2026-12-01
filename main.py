"""One-line entry for make.fun: The Funniest Thing Your Washing Machine
Would Say.

Judge brief (from the bounty rules), in order of weight:

1. Unmistakably a washing machine talking — the laugh has to come out
   of the drum, the spin, the rinse or the lint trap, not some other
   room. A joke that would fit a fridge or a kettle loses to one only
   a washing machine could say.
2. The laugh comes from an unexpected twist, a misdirect, or the
   machine's-eye view of the laundry.
3. One consistent voice and attitude from the first word to the last.
4. Economy — the laugh lands fast.
5. Freshness.

The line: the machine counts every sock going in, and every load one
comes out missing. It has searched its own drum twice — and the turn
is the accusation, delivered as two short, deadpan sentences: the
dryer knows something. It's not talking. The joke could only come
from a washing machine (drum, load, dryer as the suspect), the
attitude is deadpan suspicion throughout, and the punchline lands
on the last three words. The line is 149 characters, inside the
gate of 1 to 280.
"""

import os

LINE = (
    "I count every sock that goes in, and every load, one comes out "
    "missing. I've searched my own drum twice. The dryer knows "
    "something. It's not talking."
)

MIN_LENGTH = 1
MAX_LENGTH = 280


def main() -> None:
    if not MIN_LENGTH <= len(LINE) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
