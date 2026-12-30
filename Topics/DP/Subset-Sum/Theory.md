# Subset Sum

[Questions for this](Questions.md) | [Home](../../../README.md)

Knapsack where only "possible or not" is asked. New to it? Read [Knapsack](../Knapsack/Theory.md) first.

## The question
There are n items with values v[i]. Can some of them add up to exactly C?

## Thinking of the dp
Sum j can be made if
- it was already possible without this item, or
- j-v[i] was possible, and now we add this item

dp[0]=true always, by taking nothing.

## Template
Each item once. TC = O(n*C). (1 based indexing of i)
```cpp
vector<bool>dp(C+1,false);
dp[0]=true;
for(int i=1;i<=n;i++){
    for(int j=C;j>=v[i];j--){
        if(dp[j-v[i]]){
            dp[j]=true;
        }
    }
}
```
j goes down so that each item is used once, same reason as 0/1 knapsack.

**Use case:** v = 2 3 7, C=9

| after item | sums which can be made (till 9) |
|---|---|
| start | 0 |
| 2 | 0 2 |
| 3 | 0 2 3 5 |
| 7 | 0 2 3 5 7 9 |

dp[9] is true, 2+7. And see that **one run gives the answer for all the sums from 0 to C**, not only for C. Many questions use this.

If n*C is too big, use [Bitset](../Bitset/Theory.md), it is about 64 times faster.

## What to look for
- "divide into two groups": if one group has sum s, the other has total-s. So only one group has to be made.
- "as close as possible to some value": find all the possible sums, then pick the closest one
- a fixed number of things (k zeros, n-k ones) to be given to blocks: block sizes are the items
- "count must be a multiple of m": keep only the remainder, dp has just m places, and j becomes `(j+x)%m`

## Ideas and their questions
<!-- ideas:start -->
- [Take it or not take it](Questions.md#take-it-or-not-take-it): Subset Sum Problem
- [Two groups means only one group has to be made](Questions.md#two-groups-means-only-one-group-has-to-be-made): Partition Equal Subset Sum, Partition Into Two Subsets With Minimum Difference, Maple and Tree Beauty (Easy and Hard)
- [Only the remainder matters](Questions.md#only-the-remainder-matters): Cherry Tree, Sum (subsequence divisible by m)
<!-- ideas:end -->
