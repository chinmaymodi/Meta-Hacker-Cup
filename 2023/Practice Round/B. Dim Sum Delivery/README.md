[Meta-Hacker-Cup](../../../) / [2023](../../) / [Practice Round](../) / B. Dim Sum Delivery

# B. Dim Sum Delivery

Nim Sum Dim Sum, a bustling local dumpling restaurant, has two game theory-loving servers named Alice and Bob. Its dining area can be represented as a two-dimensional grid of R rows (numbered 1..R from top to bottom) by C columns (numbered 1..C from left to right). Currently, both of them are standing at coordinates (1,1) where there is a big cart of dim sum. Their job is to work together to push the cart to a customer at coordinates (R,C). To make the job more interesting, they've turned it into a game.

Alice and Bob will take turns pushing the cart. On Alice's turn, the cart must be moved between 1 and A units down. On Bob's turn, the cart must be moved between 1 and B units to the right. The cart may not be moved out of the grid. If the cart is already at row R on Alice's turn or column C on Bob's turn, then that person loses their turn.

The "winner" is the person to ultimately move the cart to (R,C) and thus get all the recognition from the customer. Alice pushes first. Does she have a guaranteed winning strategy?

Constraints: 1 <= T <= 500, 2 <= R,C <= 10^9, 1 <= A < R, 1 <= B < C.

Input Format: Input begins with an integer T, the number of test cases. Each case will contain one line with four space-separated integers, R, C, A, and B.

Output Format: For the ith test case, print "Case #i: " followed by "YES" if Alice has a guaranteed winning strategy, or "NO" otherwise.

## Approach

Moving 1 cell at a time is optimal. Alice needs R-1 down moves, taking R-1 turns. Bob needs C-1 right moves, C-1 turns. The winner is whoever places the cart at (R,C), i.e. whoever completes their own dimension LAST. Alice completes later than Bob iff R-1 >= C because Alice goes first; i.e., R > C. Hence Alice has a guaranteed winning strategy exactly when R > C; Bob wins when R <= C.

## Complexity

O(1) time, O(1) space.

## Time

~0.001 seconds.

Solved: 5 December 2026.
