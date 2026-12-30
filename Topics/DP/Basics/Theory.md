# DP Basics

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
We use DP when the answer of the current state can be found using **only the states already found**. So store them, and never calculate the same thing again.

Another use: there are too many cases, but with some observation they become a few. Example: for "divisible by 3", the numbers 0 1 2 3 4 5 6 7... are just the remainders 0, 1, 2.

## The three things to decide
1. **State:** what does dp[i] mean? Write it in words before the code.
2. **Transition:** how to get it from the older states.
3. **Base case:** the states which are known directly.

If the state is right, the rest is easy.

## From recursion to dp, with one example
Frog Jump: the frog is at stair n and it came from n-1 or n-2. Least cost?

**1. Recursion.** Just write what is said. But the same stair is solved again and again, so it is about 2^n.

![same states again and again](../../../images/recursion-tree.png)

```cpp
int recur(vector<int>&h,int n){
    if(n==0){
        return 0;
    }else if(n==1){
        return abs(h[1]-h[0]);
    }
    return min(abs(h[n]-h[n-1])+recur(h,n-1),abs(h[n]-h[n-2])+recur(h,n-2));
}
```
**2. Memoisation.** Same code, but store the answer the first time and return it directly later. TC = O(n).
```cpp
int recur(vector<int>&h,int n,vector<int>&dp){
    if(dp[n]!=-1){
        return dp[n];
    }
    if(n==0){
        return dp[n]=0;
    }else if(n==1){
        return dp[n]=abs(h[1]-h[0]);
    }
    return dp[n]=min(abs(h[n]-h[n-1])+recur(h,n-1,dp),abs(h[n]-h[n-2])+recur(h,n-2,dp));
}
```
**3. Table.** Start from the base case and fill upwards. No recursion.
```cpp
vector<int>dp(n);
dp[0]=0;
dp[1]=abs(h[1]-h[0]);
for(int i=2;i<n;i++){
    dp[i]=min(abs(h[i]-h[i-1])+dp[i-1],abs(h[i]-h[i-2])+dp[i-2]);
}
```
**4. Less space.** dp[i] uses only the last two, so keep only two variables.

For h = 10 20 30 10 all of them give 20.

## Usual states
- **subarray:** dp[i] = answer for the subarray **ending at i**. Transition: add this element to the previous subarray, or start a new one from here.
- **subsequence:** dp[i] = answer for the subsequences from the beginning **till i**, it may or may not include i. Transition: take or not take.

This is not compulsory. Some questions need something else.

Also represent everything in terms of the index, do all the possible things on that index, then:
- counting: sum of all
- minimum or maximum: min or max of all

## When there is a second value in the state
- **it is small** (like points<=5000, or k<=20): store the best answer for each of its values, dp[i][j]
- **it is big** (like number of people): it can't be an index. Keep the best value itself, for each of the few choices.

## What to look for
- greedy fails, because a choice now affects later ones
- assume you know the full answer for everything on the left. Can you continue it with this element?
- constraints like n<=5000, or one of the values being very small

## Keep in mind
- write the meaning of the state in a comment. Losing track of it wastes a lot of time.
- map as dp gives TLE many times. Use a vector if the values can be an index.
- if two old states reach the same new state, use max/min/sum and don't overwrite
- dp on graphs and trees isn't something new. It is the same as arrays, but the connection is given by the edges.

## Ideas and their questions
<!-- ideas:start -->
- [The last step decides](Questions.md#the-last-step-decides): Frog Jump
- [Take it or leave it](Questions.md#take-it-or-leave-it): House Robber I and II
- [Store what was done last](Questions.md#store-what-was-done-last): Ninja Training
- [Join the previous one or start new](Questions.md#join-the-previous-one-or-start-new): Maximum Subarray
- [Which phase are we in](Questions.md#which-phase-are-we-in): New Rating
- [Only a few cases are really possible](Questions.md#only-a-few-cases-are-really-possible): Gerrymandering, Abhinav's Lost Array
- [Best answer for each value of the second thing](Questions.md#best-answer-for-each-value-of-the-second-thing): Attribute Checks, Sleeping Schedule, Jellyfish and Mex
- [Fix the final answer first](Questions.md#fix-the-final-answer-first): Rank Subsequence
- [Go from the back and store how far it stays good](Questions.md#go-from-the-back-and-store-how-far-it-stays-good): Good Schedule
- [All of it goes to one side](Questions.md#all-of-it-goes-to-one-side): Scammy Game Ad
- [When greedy can't choose](Questions.md#when-greedy-cant-choose): Color Rows and Columns, New Rating
<!-- ideas:end -->
