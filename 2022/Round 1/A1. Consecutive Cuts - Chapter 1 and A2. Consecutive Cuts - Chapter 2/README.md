[Meta-Hacker-Cup](../../../) / [2022](../../) / [Round 1](../) / A1. Consecutive Cuts - Chapter 1 and A2. Consecutive Cuts - Chapter 2

# A1. Consecutive Cuts - Chapter 1 and A2. Consecutive Cuts - Chapter 2

A cut takes between 1 and N-1 cards from the top of the deck and moves that stack to the bottom in the same order. One cut is therefore a left rotation by a nonzero amount. Given decks A and B, decide whether B can be reached from A using exactly K cuts. Print `Case #i: YES` or `Case #i: NO` for each test case.

Chapter 1 guarantees distinct card values in 1..N. Chapter 2 allows duplicate values in 1..10^9. In both chapters A and B are permutations of each other, N is at most 500000, K is at most 10^9, and the input format is T, then for each case a line `N K`, a line with A, and a line with B. A single README covers both chapters because the same script solves both input files.

## Approach

After K cuts the total rotation is `s = (k1 + ... + kK) mod N`, where every `ki` is in `1..N-1`.

The reachable rotations are:

- `K == 0`: only `s == 0`
- `N == 2`: only `s == K mod 2`, because the only legal cut is 1 card
- `N >= 3` and `K == 1`: any nonzero `s`
- `N >= 3` and `K >= 2`: any `s`, including 0

For the last case, `1 + (N-1)` adds zero modulo N, `1 + (r-1)` reaches any nonzero r, and `2 + (N-1)` reaches r = 1. Additional pairs of `1` and `N-1` fill the remaining cuts.

The script reads bytes and rewrites each deck line with `rstrip().replace(b' ', b',')`. This is faster than splitting into tokens and joining them, and it is safe for the provided input files because values are single-space separated. Decks are stored as comma-joined byte strings, so substring search is done in C.

For `K >= 2` and `N >= 3`, any rotation is accepted with `b in a + b',' + a`. For `K == 1`, or for odd `K` when `N == 2`, the script checks only nonzero rotations by building `parts[1:] + parts[:-1]` from the token list. This avoids using `a != b` as the nonzero test, which would be wrong for Chapter 2 decks with duplicate values.

## Correctness

One cut changes the deck by a nonzero left rotation, and rotations compose additively modulo N, so any sequence of K cuts produces exactly one of the reachable residues described above.

For `K == 0` and even `K` with `N == 2`, only the original deck is reachable, so equality is required. For odd `K` with `N == 2`, the only reachable deck is the one-card rotation, which is exactly what the nonzero-rotation check tests. For `K == 1` and `N >= 3`, each legal cut size is a distinct nonzero rotation, and the token rotation string contains every nonzero rotation as a contiguous window. For `K >= 2` and `N >= 3`, the construction in the approach reaches every residue, so the doubled-decks substring test is exact.

Because card values are decimal integers, a comma separator cannot appear inside a token. A substring of `a + ',' + a` with the same token count as `b` must start on a token boundary, so a match is exactly a rotation and cannot be a partial-token false positive.

## Complexity

Each test case scans the input line once and performs one or two substring searches over strings of length proportional to N digits. Time is O(total digits), effectively O(N) for these constraints. Memory is O(N) for the token list and joined strings of the current test case.

## Time

~0.749 seconds.

This is the combined time for both input files in one run.

Solved: 28 November 2026.

## Lessons

- A cut is a rotation, but "some rotation" is not enough. Exactly K cuts constrains which rotation residues are reachable.
- `a != b` is not a valid nonzero-rotation test when values can repeat. Build the nonzero rotation set explicitly.
- Parsing dominated runtime. `rstrip().replace(b' ', b',')` was about 5x faster than `split` plus `join` on the real input files.
