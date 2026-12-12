#!/usr/bin/env python3
"""
Bitcoin Privacy Track - Bonus session: Collaborative Transactions
Code Orange Dev School | codeorange.dev

Count the readings. An analyst who sees a transaction asks: in how many ways
can I cut this into smaller pieces that each belong to one owner? Each way is
a "reading". One reading means no privacy. Many readings means the analyst
has to guess.

You implement four small functions. The lab runs them on five transactions,
from an ordinary payment to a CoinJoin, and checks your numbers.

    python3 sub_transactions.py              # run your code
    python3 sub_transactions.py --solution   # run the reference solution

No dependencies. Python 3.8+. Works offline. Amounts are in sats and made up.

The idea of sub-transactions and two of the examples (the batch and the
PayJoin) come from the Fungi draft chapter "Collaborative transaction
privacy": https://github.com/fungi-protocol/docs/pull/7
"""

import sys
from itertools import combinations
from typing import Dict, Iterator, List, Optional, Sequence, Tuple

Block = Tuple[Tuple[int, ...], Tuple[int, ...]]   # (input indexes, output indexes)
Reading = List[Block]                             # blocks that together use every input and output once


# ============================================================
# Data (provided)
# ============================================================

class Tx:
    """A transaction as an analyst sees it: input values and output values, nothing else."""

    def __init__(self, name: str, inputs: Sequence[int], outputs: Sequence[int], story: str):
        self.name = name
        self.inputs = list(inputs)
        self.outputs = list(outputs)
        self.story = story     # what really happened (the analyst doesn't get this)

    @property
    def fee(self) -> int:
        return sum(self.inputs) - sum(self.outputs)

    def __repr__(self):
        return f"Tx({self.name}: {len(self.inputs)} in, {len(self.outputs)} out, fee {self.fee})"


def sample_transactions() -> List[Tx]:
    return [
        Tx("A ordinary payment",
           inputs=[500_000, 300_000],
           outputs=[600_000, 199_000],
           story="One wallet pays 600,000 and gets 199,000 back as change."),

        Tx("B batch of two payments",
           inputs=[900_000, 300_000],
           outputs=[500_000, 399_500, 200_000, 99_500],
           story="Alice (900,000 in) pays 500,000 and Bob (300,000 in) pays 200,000 "
                 "in one shared transaction. Each gets their own change."),

        Tx("C payjoin",
           inputs=[900_000, 600_000],
           outputs=[1_100_000, 399_000],
           story="Alice (900,000 in) pays Bob 500,000. Bob adds a 600,000 coin of his own, "
                 "so his output is 1,100,000. The amount 500,000 is nowhere on-chain."),

        Tx("D equal-output CoinJoin",
           inputs=[250_000, 310_000, 420_000],
           outputs=[200_000, 200_000, 200_000, 49_700, 109_700, 219_700],
           story="Three people each take one 200,000 output and their own change."),

        Tx("E amounts that happen to overlap",
           inputs=[300_000, 500_000, 800_000],
           outputs=[299_700, 499_700, 799_700],
           story="Three people each move one coin to a new address in a shared transaction."),
    ]


# ============================================================
# Exercise 1: balance
# ============================================================

def balance(tx: Tx, ins: Sequence[int], outs: Sequence[int]) -> Optional[int]:
    """Value of the chosen inputs minus value of the chosen outputs.

    Args:
        tx:   the transaction
        ins:  indexes into tx.inputs
        outs: indexes into tx.outputs

    Returns:
        sum of those inputs minus sum of those outputs, in sats (can be negative)

    Example: for transaction A, balance(tx, [0], [1]) is 500_000 - 199_000 = 301_000.
    """
    # YOUR CODE HERE
    pass


# ============================================================
# Exercise 2: is this piece a sub-transaction?
# ============================================================

def is_sub_transaction(tx: Tx, ins: Sequence[int], outs: Sequence[int]) -> Optional[bool]:
    """Could these inputs and outputs be one owner's own little transaction?

    A sub-transaction pays for itself: its inputs cover its outputs, and what is
    left over is its share of the fee. So the rule in this lab is:

        - at least one input and at least one output
        - 0 <= balance <= tx.fee

    (Real analysts are stricter about the fee share. See the README.)

    Returns True or False.
    """
    # YOUR CODE HERE
    # Hint: use balance().
    pass


# ============================================================
# Provided: every reading of a transaction
# ============================================================

def readings(tx: Tx) -> Optional[List[Reading]]:
    """Every way to cut tx into sub-transactions, using your is_sub_transaction().

    The first reading is always the whole transaction as one piece. That is the
    common-input-ownership reading: "one owner did all of this".
    Returns None until Exercise 2 is implemented.
    """
    if is_sub_transaction(tx, [0], [0]) is None:
        return None

    def cut(ins: Tuple[int, ...], outs: Tuple[int, ...]) -> Iterator[Reading]:
        if not ins and not outs:
            yield []
            return
        if not ins or not outs:
            return
        first, rest = ins[0], ins[1:]
        for r in range(len(rest) + 1):
            for extra in combinations(rest, r):
                block_ins = (first,) + extra
                left_ins = tuple(i for i in rest if i not in extra)
                for k in range(1, len(outs) + 1):
                    for block_outs in combinations(outs, k):
                        if not is_sub_transaction(tx, block_ins, block_outs):
                            continue
                        left_outs = tuple(o for o in outs if o not in block_outs)
                        for tail in cut(left_ins, left_outs):
                            yield [(block_ins, block_outs)] + tail

    found = list(cut(tuple(range(len(tx.inputs))), tuple(range(len(tx.outputs)))))
    found.sort(key=len)      # fewest pieces first, so the one-owner reading comes first
    return found


# ============================================================
# Exercise 3: how strongly is each input linked to each output?
# ============================================================

def link_table(tx: Tx, all_readings: List[Reading]) -> Optional[List[List[float]]]:
    """For every (input, output) pair: in what share of the readings are they in the same piece?

    Args:
        tx:           the transaction
        all_readings: the result of readings(tx)

    Returns:
        table[i][j] = (readings where input i and output j share a piece) / (number of readings)

    1.0 means "linked in every reading": the analyst is sure, whatever else is unclear.
    This treats every reading as equally likely, which is a simplification.
    """
    # YOUR CODE HERE
    # Hint: start with a table of zeros, len(tx.inputs) rows by len(tx.outputs) columns.
    # For each reading, for each piece (ins, outs), add 1 for every i in ins and j in outs.
    # Divide by len(all_readings) at the end.
    pass


# ============================================================
# Exercise 4: what does a participant see?
# ============================================================

def insider_view(tx: Tx, my_ins: Sequence[int], my_outs: Sequence[int]) -> Optional[Tx]:
    """The transaction as seen by someone who took part in it.

    A participant knows which inputs and outputs are their own. Remove those and
    return what is left as a new Tx (same order, same name and story).
    The fewer readings the leftover has, the less privacy the others have from this insider.
    """
    # YOUR CODE HERE
    pass


# ============================================================
# Runner and self-check (provided)
# ============================================================

EXPECTED_READINGS = {"A": 1, "B": 2, "C": 1, "D": 16, "E": 6}


def _fmt_reading(tx: Tx, reading: Reading) -> str:
    def show(values: List[int], idx: int) -> str:
        # equal amounts get their position added (200,000#1) so readings can be told apart
        tag = f"#{idx}" if values.count(values[idx]) > 1 else ""
        return f"{values[idx]:,}{tag}"

    parts = []
    for ins, outs in reading:
        left = " + ".join(show(tx.inputs, i) for i in ins)
        right = " + ".join(show(tx.outputs, o) for o in outs)
        parts.append(f"[{left} -> {right}]")
    return "  ".join(parts)


def run(mod) -> int:
    """Run every exercise from module `mod`. Returns the number of failed checks."""
    txs = sample_transactions()
    by_key = {tx.name[0]: tx for tx in txs}
    passed, failed, skipped = 0, 0, 0

    def check(label: str, got, want) -> None:
        nonlocal passed, failed
        if got == want:
            passed += 1
            print(f"  ✓ {label}")
        else:
            failed += 1
            print(f"  ✗ {label}: expected {want}, got {got}")

    print("=" * 70)
    print("Collaborative Transactions Lab: count the readings")
    print("=" * 70)

    # Exercise 1
    print("\nEXERCISE 1: balance")
    a = by_key["A"]
    if mod.balance(a, [0], [1]) is None:
        skipped += 1
        print("  · balance() not implemented yet")
    else:
        check("A: input 0 minus output 1", mod.balance(a, [0], [1]), 301_000)
        check("A: all inputs minus all outputs is the fee", mod.balance(a, [0, 1], [0, 1]), a.fee)
        check("C: Alice's input minus Bob's output is negative", mod.balance(by_key["C"], [0], [0]), -200_000)

    # Exercise 2
    print("\nEXERCISE 2: is_sub_transaction")
    b = by_key["B"]
    if mod.is_sub_transaction(b, [0], [0]) is None:
        skipped += 1
        print("  · is_sub_transaction() not implemented yet")
    else:
        check("B: Alice's input with her payment and change", mod.is_sub_transaction(b, [0], [0, 1]), True)
        check("B: Alice's input with only her payment (too much left over)", mod.is_sub_transaction(b, [0], [0]), False)
        check("B: Bob's input cannot fund Alice's payment", mod.is_sub_transaction(b, [1], [0]), False)
        check("B: no outputs is not a sub-transaction", mod.is_sub_transaction(b, [0], []), False)
        check("B: the whole transaction counts", mod.is_sub_transaction(b, [0, 1], [0, 1, 2, 3]), True)

    # Readings (provided code, driven by Exercise 2)
    print("\nREADINGS: every way to cut each transaction into sub-transactions")
    all_readings: Dict[str, List[Reading]] = {}
    for tx in txs:
        key = tx.name[0]
        found = mod.readings(tx)
        if found is None:
            skipped += 1
            print(f"  · {tx.name}: needs Exercise 2")
            continue
        all_readings[key] = found
        check(f"{tx.name}: {EXPECTED_READINGS[key]} reading(s)", len(found), EXPECTED_READINGS[key])
        for reading in found[:4]:
            print(f"        {_fmt_reading(tx, reading)}")
        if len(found) > 4:
            print(f"        ... and {len(found) - 4} more")

    # Exercise 3
    print("\nEXERCISE 3: link_table")
    if "D" not in all_readings or mod.link_table(by_key["D"], all_readings["D"]) is None:
        skipped += 1
        print("  · link_table() not implemented yet")
    else:
        d = by_key["D"]
        table = mod.link_table(d, all_readings["D"])
        rounded = [[round(x, 3) for x in row] for row in table]
        check("D: input 0 and its own change (output 3) are linked in every reading", rounded[0][3], 1.0)
        check("D: input 0 and an equal output (output 0)", rounded[0][0], 0.5)
        check("D: input 0 and someone else's change (output 4)", rounded[0][4], 0.25)
        tb = mod.link_table(by_key["B"], all_readings["B"])
        check("B: Alice's input and Bob's payment", round(tb[0][2], 3), 0.5)
        print("\n  Link table for D (rows = inputs, columns = outputs):")
        print("            " + "".join(f"{v:>10,}" for v in d.outputs))
        for i, row in enumerate(rounded):
            print(f"  {d.inputs[i]:>9,} " + "".join(f"{x:>10.2f}" for x in row))

    # Exercise 4
    print("\nEXERCISE 4: insider_view")
    d = by_key["D"]
    view = mod.insider_view(d, [0], [0, 3])
    if view is None:
        skipped += 1
        print("  · insider_view() not implemented yet")
    else:
        check("D seen by participant 0: inputs left", view.inputs, [310_000, 420_000])
        check("D seen by participant 0: outputs left", view.outputs, [200_000, 200_000, 109_700, 219_700])
        if "D" in all_readings:
            r1 = mod.readings(view)
            check("D seen by participant 0: readings left", len(r1), 3)
            two = mod.insider_view(d, [0, 1], [0, 1, 3, 4])
            check("D seen by participants 0 and 1 together: readings left", len(mod.readings(two)), 1)
            c_view = mod.insider_view(by_key["C"], [0], [1])
            check("C seen by Alice: nothing left to guess", (c_view.inputs, c_view.outputs), ([600_000], [1_100_000]))

    print("\n" + "=" * 70)
    print("WHAT REALLY HAPPENED")
    print("=" * 70)
    for tx in txs:
        print(f"  {tx.name}: {tx.story}")

    print("\n" + "=" * 70)
    print("REFLECTION QUESTIONS (discuss in pairs)")
    print("=" * 70)
    print("""
    1. C is a payjoin and has exactly one reading here, the same as the ordinary
       payment A. Is that a failure of the payjoin or the whole point of it?
       What does the analyst conclude, and are they right?

    2. In D the equal outputs are 50% linked to each input, but each change
       output is 100% linked to one input. What should a participant never do
       with their change afterwards?

    3. E has 6 readings although nobody tried to hide anything. Where does the
       ambiguity come from? Would it survive if the three coins had values
       like 312,417, 498,003 and 801,150?

    4. Exercise 4: one participant of D still faces 3 readings. Two participants
       who compare notes face 1. What does that say about joining a CoinJoin
       where you don't know who the other participants are?

    5. Every count in this lab looks at one transaction alone. Name two things
       that happen later on-chain and remove readings after the fact.
    """)

    print("=" * 70)
    total = passed + failed
    if skipped and not total:
        print("Nothing implemented yet. Start with Exercise 1.")
    else:
        note = f", {skipped} part(s) not implemented yet" if skipped else ""
        print(f"{passed}/{total} checks passing{note}")
        if not failed and not skipped:
            print("All green. Bring your answers to the reflection questions to the session. 🟠")
    print("=" * 70)
    return failed


def _load_solution():
    """Swap in the four functions from solutions/sub_transactions.py."""
    import importlib.util
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solutions", "sub_transactions.py")
    spec = importlib.util.spec_from_file_location("sub_transactions_solution", path)
    solution = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(solution)
    for name in ("balance", "is_sub_transaction", "link_table", "insider_view"):
        globals()[name] = getattr(solution, name)


if __name__ == "__main__":
    if "--solution" in sys.argv[1:]:
        _load_solution()
    sys.exit(1 if run(sys.modules[__name__]) else 0)
