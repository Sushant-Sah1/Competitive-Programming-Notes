# Partition Problems

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The array (or tree) is cut into parts, and each part must satisfy something. Find if it is possible, the most parts, or the number of ways.

## Think of the cuts and not the parts
A part from i to j often depends only on something at i and at j (like the prefix sums). Then each cut place is allowed or not allowed **by itself**.
- possible: enough allowed places
- count: choose m-1 of the allowed places

![allowed cut places](../../../images/cuts.png)

## What must be the same in all parts?
If every part has the same median or XOR, then the whole array tells it directly. So this value is known before cutting.

## Do we need so many parts?
If 3 neighbouring parts can be joined and it is still valid, then the count can be made small. So check only 2 or 3 parts.

## With dp
dp[i] = answer for the first i elements. For the last part try every start j: `dp[i]` from `dp[j]`, if the part from j to i is good. It is O(n^2), so for n<=5000.

## Greedy
If the last part can be anything, finish the first parts as early as possible.

## Ideas and their questions
<!-- ideas:start -->
- [Find the allowed cut places](Questions.md#find-the-allowed-cut-places): Reverse Partition
- [The whole array tells the value](Questions.md#the-whole-array-tells-the-value): Median Partition, Nimish and Partitioning
- [Join the parts](Questions.md#join-the-parts): Nimish and Partitioning
- [Finish each part as early as possible](Questions.md#finish-each-part-as-early-as-possible): Predominant Frequency Division
<!-- ideas:end -->
