[Meta-Hacker-Cup](../../../) / [2016](../../) / [Qualification Round](../) / C. The Price is Correct

# C. The Price is Correct

Given N boxes containing positive integers B1 through BN in order, and a tricycle price P, count the contiguous sequences of boxes whose sum is at most P. A sequence is defined by its starting and ending box indices.

## Approach

All prices are positive, so a sliding window works. Keep two indices, left and right, and the sum of the current window. For each right, add B[right] to the sum, then advance left while the sum exceeds P. After that, every window ending at right with a start in [left, right] is valid, so add right - left + 1 to the answer.

The all-fit shortcut handles cases where the sum of the whole array is at most P. Every subarray is valid in that case, so the answer is N * (N + 1) // 2 without scanning the window.

## Complexity

O(N) time per test case. Each element enters and leaves the window at most once. O(N) space for the input array.

## Time

~0.112 seconds.

Solved: 4 December 2026.

## Lessons

- With positive prices, every suffix of the current window is also valid, so the number of valid windows ending at right is right - left + 1.
- Reading the input in binary and parsing with map(int, ...) avoids text decoding overhead.
