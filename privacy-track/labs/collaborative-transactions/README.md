# Collaborative Transactions Lab (bonus session): Count the Readings

An analyst looks at a transaction and asks: in how many ways can I cut this into smaller pieces that each belong to one owner? Each way is a **reading**. One reading means no privacy. Many readings means the analyst has to guess.

You implement four small functions and run them on five transactions: an ordinary payment, a batch, a payjoin, an equal-output CoinJoin, and one where the amounts overlap by accident.

```bash
python3 sub_transactions.py              # run your code, exercise by exercise
python3 sub_transactions.py --solution   # run the reference solution
```

No dependencies. Python 3.8+. Works offline.

| Exercise | You build | What you learn |
|---|---|---|
| `balance` | Inputs minus outputs for any piece of a transaction | The only arithmetic an analyst needs |
| `is_sub_transaction` | The test for "this piece could be one owner's own transaction" | A piece has to pay for itself |
| `link_table` | How often each input shares a piece with each output | Equal outputs are ambiguous, change is not |
| `insider_view` | The transaction as one participant sees it | Your privacy from the other participants is smaller than your privacy from outsiders |

Unimplemented functions are skipped, so you can go one at a time. The lab counts the readings for you once `is_sub_transaction` works.

## What to look for

- **The payjoin has one reading**, the same as an ordinary payment. That is the design: it hides inside the "one owner" reading, and that reading is wrong
- **The CoinJoin has 16 readings**, but every change output stays 100% linked to one input
- **One CoinJoin participant still faces 3 readings. Two who compare notes face 1.** If the other "participants" are one person, you had no privacy from them

## Where this comes from

The idea of sub-transactions, and the batch and payjoin examples (scaled to sats), come from the draft chapter *Collaborative transaction privacy* of the [Fungi protocol docs](https://github.com/fungi-protocol/docs), under review in [docs#7](https://github.com/fungi-protocol/docs/pull/7). Read it for the full argument: what happens to these counts when you look at the whole transaction graph instead of one transaction.

## What this lab simplifies

- **Fees.** A piece counts as a sub-transaction when its inputs cover its outputs and it pays between 0 and the whole fee. A real analyst also checks that each piece's fee share fits its size
- **Every reading counts the same.** A real analyst weighs readings: by wallet fingerprints (S4), by what the coins did before, and by how they are spent later
- **One transaction at a time.** Readings get removed after the fact, for example when two outputs of a CoinJoin are spent together. That is the main point of the session, and this lab can't show it
- **Small transactions only.** The search tries every combination, so it gets slow as transactions grow
- The amounts are made up. They are not real transactions

## Proof of work (pick one)

- All checks green, and written answers to the five reflection questions
- Add a sixth transaction that teaches something the five don't, with a test, and open a PR here ([how](../../CONTRIBUTING.md))
- A Rust version of this lab
