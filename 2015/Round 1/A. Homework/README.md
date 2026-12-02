[Meta-Hacker-Cup](../../../) / [2015](../../) / [Round 1](../) / A. Homework

# A. Homework

Each test case gives a range [a, b] and a number k. Count how many integers in that range have exactly k distinct prime factors, the problem's "primacity". Values reach 10^7 and there are up to 100 test cases.

## Approach

Build a `bytearray` where index n holds the primacity of n, then answer all queries offline.

Only the largest `b` in the input is sieved, not a fixed 10,000,000. Even numbers all contain the factor 2, so that slice is filled at once with `omega[2::2] = b"\x01" * (max_b // 2)`. Odd candidates are scanned in order; when `omega[p]` is still 0 then p is prime, and every multiple of p gains one distinct factor through `omega[p::p] = omega[p::p].translate(INC)`, where `INC` maps each byte to itself plus one. The addition runs inside `bytes.translate`, so no Python-level inner loop touches the multiples.

Queries are answered as a sweep instead of with prefix arrays. Each query becomes two events, `-1` at `a-1` and `+1` at `b`, sorted by coordinate. The sweep walks the events in order and keeps one running counter per primacity actually asked for. Every stretch between two consecutive event coordinates is counted with `bytes.count`, so each byte of the range is examined once per queried primacity, in C. Queries with `k > 8` answer 0 immediately, since no number up to 10^7 has more than eight distinct prime factors.

## Complexity

Sieving is O(n log log n) with O(n) bytes of memory, where n is the largest `b` in the input. The sweep costs O(n) bytes counted per distinct queried k, plus O(t log t) to sort 2t events. Space is O(n + t).

## Time

~0.596 seconds.

Solved: 2 December 2026.

## Lessons

- The first version used two arrays of ten million entries: a list counting distinct prime factors, and a list of 9-tuples holding prefix counts up to each index. It was correct but took about 10.2 seconds on the full input, and second list alone allocated ten million tuples.
- Differences between that version and this one:
  - The sieve covers only the largest `b` in the input instead of a hardcoded 10,000,000, so small inputs do not pay for the full range.
  - `primacity` is a `bytearray` instead of a list of Python ints, about 10 MB instead of about 80 MB.
  - Factor 2 is counted by one slice assignment instead of an inner loop over every even number.
  - Multiples of odd primes are incremented with `bytes.translate` over a slice, so the counting happens in C, and only odd numbers are tested for primality, which halves the outer loop.
  - The ten million prefix-count tuples are gone. Queries are answered by an offline sweep over two events per query instead of by two array lookups.
  - Each stretch between consecutive event coordinates is counted with `bytes.count` for only the primacities that are queried, so nothing is stored per index and no Python loop runs over the range.
  - Answers are kept in query order, so the output file is unchanged.
- Effect, measured on the same input: the sieve dropped from 2.83 seconds in a Python loop to 0.68 seconds with `translate`, and the query pass from 2.99 seconds to 0.06 seconds.
- The general lesson: in base Python, the fast primitives in the standard library are slicing, `bytes.translate`, and `bytes.count`. They turn per-element Python work into whole-slice C work, which is where nearly all of the eleven seconds went.
