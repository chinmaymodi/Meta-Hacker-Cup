[Meta-Hacker-Cup](../../../) / [2022](../../) / [Round 1](../) / B1. Watering Well - Chapter 1 and B2. Watering Well - Chapter 2

# B1. Watering Well - Chapter 1 and B2. Watering Well - Chapter 2

Boss Rob has $N$ trees at coordinates $(A_i, B_i)$. For a potential well at $(X, Y)$, the inconvenience is the sum of squared Euclidean distances from that well to every tree. The task is to sum the inconvenience over $Q$ well locations and print the result modulo $M = 1000000007$.

Chapter 1 limits every coordinate to $0 \le v \le 3000$. Chapter 2 allows $0 \le v \le 10^9$. In both chapters $N$ and $Q$ are each at most $500000$, the total of $N + Q$ over all test cases is at most $3000000$, tree coordinates are distinct within a case, and well coordinates are distinct within a case.

A single README covers both chapters because the same script solves both input files.

## Approach

For one well $(X, Y)$, expand the squared distance to tree $i$:

$$
(X - A_i)^2 + (Y - B_i)^2
= X^2 + Y^2 - 2 X A_i - 2 Y B_i + A_i^2 + B_i^2
$$

Summing over the $N$ trees gives the inconvenience at that well:

$$
I(X, Y)
= \sum_{i=1}^{N} \left((X - A_i)^2 + (Y - B_i)^2\right)
= N(X^2 + Y^2) - 2 X S_A - 2 Y S_B + S_2
$$

where the tree-side sums are:

$$
S_A = \sum_{i=1}^{N} A_i, \qquad
S_B = \sum_{i=1}^{N} B_i, \qquad
S_2 = \sum_{i=1}^{N} (A_i^2 + B_i^2)
$$

Summing $I(X_j, Y_j)$ over all $Q$ wells gives the final answer:

$$
\text{answer}
= \sum_{j=1}^{Q} I(X_j, Y_j)
= N T_2 - 2 S_A T_X - 2 S_B T_Y + Q S_2
$$

where the well-side sums are:

$$
T_X = \sum_{j=1}^{Q} X_j, \qquad
T_Y = \sum_{j=1}^{Q} Y_j, \qquad
T_2 = \sum_{j=1}^{Q} (X_j^2 + Y_j^2)
$$

The script computes $S_A$, $S_B$ and $S_2$ from the trees, then $T_X$, $T_Y$ and $T_2$ from the wells. $S_A$, $S_B$ and $S_2$ are reduced modulo $M$ because modular addition and multiplication commute with reduction. The well-side sums are left as Python integers and the entire expression is reduced once at the end. With coordinates up to $10^9$ these intermediates stay around 100 bits, which Python handles natively.

The input is parsed with one `f.read().split()` call instead of millions of `readline()` calls. Coordinates are kept in flat lists, and strided slices build the x and y columns. Squaring uses `map(mul, xs, xs)` so the loop stays in C. Output lines are accumulated and written with `writelines`.

The script calls the tree count `m` and the well count `n`, so `n * s1` in the code is $N T_2$, `- 2 * sx * sum(tx)` is $-2 S_A T_X$, and `len(tx) * ss` is $Q S_2$.

## Correctness

The expansion of $(X - A_i)^2 + (Y - B_i)^2$ is exact over the integers, so the per-well inconvenience formula is identical to the sum of squared Euclidean distances.

Summing the per-well formula over all $Q$ wells groups the terms into the four aggregate sums in the final expression. This removes the $NQ$ work without changing the value.

Reducing $S_A$, $S_B$ and $S_2$ modulo $M$ is valid because addition and multiplication preserve congruence modulo $M$. The final `% mi` normalises the negative cross terms, and Python returns a non-negative residue for a positive modulus. Distinctness of coordinates is guaranteed by the problem but is not needed by the algorithm.

## Complexity

Each test case is processed in $O(N + Q)$ time and $O(N + Q)$ memory for the current case's coordinate lists. Across all cases the work is $O(\sum (N + Q))$, bounded by $3000000$. There is no $NQ$ loop and no pairwise distance matrix.

## Time

~2.748 seconds.

Solved: 30 November 2026.

## Lessons

- Expand the double sum before writing the inner loop. Four aggregate sums replace $500000$ squared-distance evaluations per case.
- Periodic modding was slower than one final mod. The measured tree loop was about 0.59s with a single final mod and 0.66s to 0.77s when modding every 64 to 1024 terms.
- `sum(map(mul, xs, xs))` was faster than a generator expression for squares. It also keeps only a few accumulators alive instead of growing one large total per tree.
- File parsing dominated the original runtime. Reading and splitting the whole file once was worth about 3x on its own.
