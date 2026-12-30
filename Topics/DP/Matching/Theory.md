# Matching Two Strings

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Same table as [LCS](../LCS/Theory.md): dp[i][j] is for the first i characters of one string and the first j of the other. But here the question isn't about the longest common part. It is about converting, counting or checking a match.

## How to think
Look only at the last characters i and j, and write what can happen to them. Each choice is one neighbour:

| Neighbour | Meaning |
|---|---|
| dp[i-1][j-1] | both characters are finished |
| dp[i-1][j] | character i is finished, j stays |
| dp[i][j-1] | character j is finished, i stays |

Then join the choices by what is asked:
- **count ways:** add them
- **least steps:** 1 + min
- **possible or not:** or

## The three basic ones

| Question | Match | No match |
|---|---|---|
| [Distinct Subsequences](../../../Questions/Distinct-Subsequences.md) | dp[i-1][j-1] + dp[i][j-1] | dp[i][j-1] |
| [Edit Distance](../../../Questions/Edit-Distance.md) | dp[i-1][j-1] | 1 + min of all three |
| [Wildcard Matching](../../../Questions/Wildcard-Matching.md) | dp[i-1][j-1] | false, but for `*` it is the or of all three |

## Base case
Think of one string being empty.
- count: the empty one can be made in 1 way
- least steps: delete or insert everything, so i or j
- match: empty with empty is true

## Use case
Edit distance of ab and b:

| | "" | b |
|---|---|---|
| "" | 0 | 1 |
| a | 1 | 1 |
| b | 2 | 1 |

Last cell: b matches b, so take the diagonal, which is dp for (a, "") = 1. Delete a.

## Less space
- two rows always work, as only the previous row is used
- one array works if both values come from the previous row. Then loop from the back, same as 0/1 knapsack.

![when one array is enough](../../../images/distinct-2.png)

## Ideas and their questions
<!-- ideas:start -->
- [Count the ways](Questions.md#count-the-ways): Distinct Subsequences
- [Insert, delete, replace](Questions.md#insert-delete-replace): Edit Distance, Palindromic Distance
- [One symbol which matches many](Questions.md#one-symbol-which-matches-many): Wildcard Matching
<!-- ideas:end -->
