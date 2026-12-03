[Meta-Hacker-Cup](../../../) / [2016](../../) / [Round 1](../) / A. Coding Contest Creation

# A. Coding Contest Creation

N existing problems in a fixed order, each with a difficulty from 1 to 100. Build contests of exactly 4 problems whose difficulties strictly increase with jumps of at most 10, inserting new problems of any difficulty in 1..100 anywhere, while keeping the originals in their original order. Minimize the number of inserted problems. Up to 50 cases with N up to 100,000.

## Approach

The number of insertions is fixed by the number of contests. A list of C contests holds 4C problems, so insertions = 4C - N, and minimizing insertions is the same as minimizing contests.

Contests are consecutive blocks of 4, so each block covers a contiguous run of 1 to 4 originals, and the blocks are independent: nothing relates the last difficulty of one contest to the first of the next. The answer is therefore a single left-to-right pass.

Greedy: keep taking originals into the current contest while the next one still fits, and close the contest only when it does not. This is optimal because f(i), the minimum number of contests for the first i originals, is non-decreasing in i. Any cover of the first j originals restricts to a cover of the first i < j by dropping the runs entirely past i, so f(i) <= f(j). With f non-decreasing, f(i) = 1 + min over feasible run lengths k of f(i + k), so the minimum is at the largest feasible k.

Inside a contest, an original in slot s (0-based) needs s problems below it and 3 - s above it, all inside 1..100, so s >= i - 97. Two consecutive originals with difference gap need ceil(gap / 10) slots between them, and gap >= 1 already guarantees at least one. The earliest slot satisfying both is always best: a later slot costs more insertions now, leaves fewer slots for the rest of the contest, and tightens the 10-gap ceiling without loosening the 100 ceiling. Hence

    slot = max(used - 1 + ceil(gap / 10), i - 97)

where used is the number of filled slots, so the previous original sits in slot used - 1. That costs slot - used insertions. If slot would reach 4, or if the difficulty does not increase, the contest closes with 4 - used insertions and the same original opens the next one at slot max(0, i - 97).

That max(0, i - 97) term is the only reason problems are ever placed before an original. Difficulties 98, 99 and 100 need 1, 2 and 3 smaller problems under them, so they cannot open a contest in slot 0.

## Complexity

O(N) time per case, one pass, no per-element allocation, O(1) extra space. ceil(gap / 10) and max(0, i - 97) come from two 101-entry tables built once at import.

## Time

~0.244 seconds.

Solved: 3 December 2026.