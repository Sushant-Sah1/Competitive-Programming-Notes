# DP Basics: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [The last step decides](#the-last-step-decides): Frog Jump
- [Take it or leave it](#take-it-or-leave-it): House Robber I and II
- [Store what was done last](#store-what-was-done-last): Ninja Training
- [Join the previous one or start new](#join-the-previous-one-or-start-new): Maximum Subarray
- [Which phase are we in](#which-phase-are-we-in): New Rating
- [Only a few cases are really possible](#only-a-few-cases-are-really-possible): Gerrymandering, Abhinav's Lost Array
- [Best answer for each value of the second thing](#best-answer-for-each-value-of-the-second-thing): Attribute Checks, Sleeping Schedule, Jellyfish and Mex
- [Fix the final answer first](#fix-the-final-answer-first): Rank Subsequence
- [Go from the back and store how far it stays good](#go-from-the-back-and-store-how-far-it-stays-good): Good Schedule
- [All of it goes to one side](#all-of-it-goes-to-one-side): Scammy Game Ad
- [When greedy can't choose](#when-greedy-cant-choose): Color Rows and Columns, New Rating
<!-- ideas:end -->

## The last step decides
**Idea:** think only about the last move. List all the places it can come from, and take the best.

### Frog Jump
- the last jump is from i-1 or i-2
- dp[i] = min of both with the cost of that jump

[Open the question](../../../Questions/Frog-Jump.md)

## Take it or leave it
**Idea:** for each element there are two worlds, with it and without it. Take the better one.

### House Robber I and II
- take: a[i]+dp[i-2], as the neighbour is not allowed
- leave: dp[i-1]
- in a circle, solve once without the first and once without the last

[Open the question](../../../Questions/House-Robber-I-and-II.md)

## Store what was done last
**Idea:** if the next step depends on the previous one, "best till i" is not enough. Keep a separate best for each way of ending.

### Ninja Training
- dp[i][j] = best till day i with training j on day i
- the next day can use any other training

[Open the question](../../../Questions/Ninja-Training.md)

## Join the previous one or start new
**Idea:** for a subarray ending at i, either this element joins the subarray ending at i-1, or a new one starts at i. (Kadane)

### Maximum Subarray
- dp[i][j] = best subarray ending at i with j of the k elements used
- max(dp,0)+value does "join or start new"
- skip the states where the remaining k can't be placed

[Open the question](../../../Questions/1796D-Maximum-Subarray.md)

## Which phase are we in
**Idea:** the array is divided into parts with different rules (before, inside, after). Keep one dp value for each phase and only move forward.

### New Rating
- phases: taking, skipping, taking again
- a bigger rating is never worse later, so only the max of each phase is needed

[Open the question](../../../Questions/2029C-New-Rating.md)

## Only a few cases are really possible
**Idea:** it looks like there are too many ways, but they come down to a few types. Those types are the state.

### Gerrymandering
- the end of the filled part has only 3 shapes
- L pieces move between the shapes, two straight pieces keep the shape

[Open the question](../../../Questions/2022C-Gerrymandering.md)

### Abhinav's Lost Array
- only the remainder with 3 matters, not the number
- so 3 states for each index

[Open the question](../../../Questions/696453G-Abhinavs-Lost-Array.md)

## Best answer for each value of the second thing
**Idea:** when the second value (points, hour, count) is small, store the best answer for every value of it.

### Attribute Checks
- dp[c][j], c points received and j of them in intelligence
- strength is c-j, so it isn't stored
- all checks between two zeros are done together

[Open the question](../../../Questions/2025D-Attribute-Checks.md)

### Sleeping Schedule
- the hour of the day is the state
- two old hours can reach the same new hour, so use max

[Open the question](../../../Questions/1324E-Sleeping-Schedule.md)

### Jellyfish and Mex
- the current MEX is the state
- from MEX M, remove all copies of a smaller x to reach MEX x

[Open the question](../../../Questions/1875D-Jellyfish-and-Mex.md)

## Fix the final answer first
**Idea:** if a condition needs the final length (or final sum), loop over it. Then every condition can be checked while building.

### Rank Subsequence
- final length j is fixed, so the rank from the right is j-x
- take whenever it is allowed

[Open the question](../../../Questions/2249A-Rank-Subsequence.md)

## Go from the back and store how far it stays good
**Idea:** if a good segment stays good after removing the last element, only the furthest end is needed for each start. The state from the right gives it.

### Good Schedule
- dp[v] = furthest good day if both are waiting for episode v
- each day changes at most 2 values of dp

[Open the question](../../../Questions/2230D-Good-Schedule.md)

## All of it goes to one side
**Idea:** if every unit placed in a side grows by the same factor, there is no reason to divide. Only 2 options remain at each step.

### Scammy Game Ad
- keep {left,right} for "all to left" and "all to right"

[Open the question](../../../Questions/2078D-Scammy-Game-Ad.md)

## When greedy can't choose
**Idea:** what looks best now can be bad later, and there is no rule to choose. So keep the best of every possibility.

### Color Rows and Columns
- how many points to take from each rectangle can't be decided alone
- find the cost of every number of points for each rectangle, then knapsack

[Open the question](../../../Questions/2000F-Color-Rows-and-Columns.md)

### New Rating
- a part which reduces the rating now can still be needed later

[Open the question](../../../Questions/2029C-New-Rating.md)
