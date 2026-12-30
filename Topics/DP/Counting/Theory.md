# Counting Ways (Knapsack)

[Questions for this](Questions.md) | [Home](../../../README.md)

Same as [Subset Sum](../Subset-Sum/Theory.md), but asks **how many ways** instead of possible or not.

## Thinking of the dp
dp[j] = number of ways to make sum j with the items till now.

For a new item x, the ways to make j are
- ways without x: dp[j]
- ways with x: dp[j-x]

These two never overlap, so add them. dp[0]=1, there is one way to make 0 and it is taking nothing.

## Template
Each item once.
```cpp
int mod=1e9+7;
vector<int>dp(k+1,0);
dp[0]=1;
for(int i=0;i<n;i++){
    for(int j=k;j>=arr[i];j--){
        dp[j]=(dp[j]+dp[j-arr[i]])%mod;
    }
}
```

**Use case:** arr = 1 2 3, k=3

| after item | dp[0] | dp[1] | dp[2] | dp[3] |
|---|---|---|---|---|
| start | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 2 | 1 | 1 | 1 | 1 |
| 3 | 1 | 1 | 1 | 2 |

2 ways: {3} and {1,2}.

## Combinations or permutations
With infinite supply the order of the loops matters.

**Items outside, sum inside: combinations.** 1+1+2 and 1+2+1 are the same.
```cpp
for(auto i:coins){
    for(int j=i;j<=amount;j++){
        dp[j]+=dp[j-i];
    }
}
```
**Sum outside, items inside: permutations.** 1+1+2 and 1+2+1 are different, because for every sum we try every coin as the last one.
```cpp
for(int j=1;j<=amount;j++){
    for(auto i:coins){
        if(i<=j){
            dp[j]+=dp[j-i];
        }
    }
}
```
**Use case:** coins 1 2, amount 3. First gives 2 (1+1+1, 1+2). Second gives 3 (1+1+1, 1+2, 2+1).

In the same way, if the dp goes place by place (dp till i-th place of an array), it counts every arrangement separately. No need to multiply for permutations after it.

## Keep in mind
- **zeros:** taking 0 or not taking it gives the same sum, so every zero doubles the ways. Check if the question wants this or not.
- use mod if the ways can get big

## What to look for
- "count the ways", "how many subsets"
- two parts with given sum or difference: from `s1-s2=diff` and `s1+s2=sum` we get `s1=(diff+sum)/2`, then count the subsets with sum s1
- + and - signs: the + numbers are one subset, the - numbers are the other
- if direct formula with cases becomes too messy, find what small thing really matters (like remainder) and do dp on it

## Ideas and their questions
<!-- ideas:start -->
- [Ways with it + ways without it](Questions.md#ways-with-it--ways-without-it): Count Subsets With Sum K, Even String
- [Sum and difference fix one part](Questions.md#sum-and-difference-fix-one-part): Count Partitions With Given Difference, Target Sum
- [Boil many cases down to a few remainders](Questions.md#boil-many-cases-down-to-a-few-remainders): Abhinav's Lost Array
- [Each chosen item can be used in many ways](Questions.md#each-chosen-item-can-be-used-in-many-ways): Marble Council
<!-- ideas:end -->
