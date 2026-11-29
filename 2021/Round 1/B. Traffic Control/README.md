[Meta-Hacker-Cup](../../../) / [2021](../../) / [Round 1](../) / B. Traffic Control

# B. Traffic Control

Assign wait times to an N by M grid so that the cheapest route from the top-left corner to the bottom-right corner has duration exactly A, and the cheapest route from the top-right corner to the bottom-left corner has duration exactly B. Print Impossible when no such grid exists.

## Approach

If every cell were 1, the shortest route between opposite corners would use exactly N + M - 1 cells. A route between opposite corners must move N - 1 times in one direction and M - 1 times in the other, so it has at least N + M - 1 cells, and every cell costs at least 1. Therefore A or B below N + M - 1 makes the town impossible.

Otherwise, set every cell to 1 except the two start corners. Put A - (N + M - 2) in the top-left cell and B - (N + M - 2) in the top-right cell.

Every valid cheapest route starting at the top-left cell and visiting at least N + M - 2 more cells, each costing at least 1, can cost no less than A. Same for top-right start and B.

The two special corners are distinct because N and M are both at least 2. Their values stay within 1000 because A and B are at most 1000 and N + M - 2 is at least 2.

## Complexity

O(N * M) time per possible town to build and print the grid, and O(N * M) extra space for the constructed output. Impossible towns are O(1). The sum of N * M across all towns is at most 40000, and the shipped input holds 55 towns.

## Time

~0.005 seconds.

Solved: 29 November 2026.
