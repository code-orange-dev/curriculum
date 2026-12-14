"""
REFERENCE SOLUTION - Collaborative Transactions Lab.

Facilitators: this passes every check. Participants: try ../sub_transactions.py first.
Run with:  python3 sub_transactions.py --solution
"""

from typing import List, Sequence


def balance(tx, ins: Sequence[int], outs: Sequence[int]) -> int:
    return sum(tx.inputs[i] for i in ins) - sum(tx.outputs[o] for o in outs)


def is_sub_transaction(tx, ins: Sequence[int], outs: Sequence[int]) -> bool:
    if len(ins) == 0 or len(outs) == 0:
        return False
    return 0 <= balance(tx, ins, outs) <= tx.fee


def link_table(tx, all_readings) -> List[List[float]]:
    table = [[0.0] * len(tx.outputs) for _ in tx.inputs]
    for reading in all_readings:
        for ins, outs in reading:
            for i in ins:
                for o in outs:
                    table[i][o] += 1
    return [[count / len(all_readings) for count in row] for row in table]


def insider_view(tx, my_ins: Sequence[int], my_outs: Sequence[int]):
    inputs = [v for i, v in enumerate(tx.inputs) if i not in my_ins]
    outputs = [v for o, v in enumerate(tx.outputs) if o not in my_outs]
    return type(tx)(tx.name, inputs, outputs, tx.story)   # a new Tx with what is left
