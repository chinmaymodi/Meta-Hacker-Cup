[Meta-Hacker-Cup](../../../) / [2015](../../) / [Qualification Round](../) / A. Cooking the Books

# A. Cooking the Books

Given a number, swap at most one pair of digits to produce the smallest and largest valid numbers. The first digit cannot be swapped with a 0.

## Approach

Keep suffix stacks while scanning right to left:

- `largest_to_right`: best digit to swap in for the maximum.
- `smallest_to_right`: best digit to swap in for the minimum.
- `smallest_nonzero_to_right`: same idea, but excluding zeros. This is needed only when the first digit is being considered.

Scan positions left to right. At each position, drop stack entries at or before that position, then swap with the stack top if it improves the number. For position 0, the minimum uses the nonzero stack so the number never starts with 0. The first valid improvement is optimal because earlier digits dominate later digits, and the rightmost tied digit puts the displaced digit as far right as possible.

## Complexity

O(N) per test case, where N is the number of digits. N is at most 9.

## Time

~0.002 seconds.

Solved: 1 December 2026.

## Lessons

- The first version handled the leading-zero rule by skipping a 0 candidate at position 0, but never tried the next smallest nonzero digit. For example, `939214502` must become `139294502`, not `909214532`.
- A single smallest-digit stack loses larger nonzero digits once a 0 is recorded. A separate `smallest_nonzero_to_right` stack preserves the fallback candidate needed at position 0.
- Brute force over all pairs can also work here because the number has at most 9 digits, but this is the more efficient version that can scale.
