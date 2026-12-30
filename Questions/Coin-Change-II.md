# Coin Change II
[LeetCode 518](https://leetcode.com/problems/coin-change-ii/description/) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** order of the loops. Coins outside and amount inside counts combinations. The opposite counts 1 1 2 and 1 2 1 as different.

<!-- used:start -->
**Used in**
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#loop-order-combinations-or-permutations): Loop order: combinations or permutations
<!-- used:end -->

## Statement
Coins with infinite supply. Count the combinations which make the amount.

## Full logic
1. dp[j] = number of ways to make j. dp[0]=1.
2. If for each amount we try every last coin, then 1+1+2, 1+2+1 and 2+1+1 are all counted. We want them as one.
3. So take one coin type and finish everything with it, then go to the next type. The coins are then always in a fixed order, and each combination is counted once.
4. Inner loop goes **up**, because a coin can be used again.

**Example:** amount 5, coins 1 2 5. Ways: 5, 2+2+1, 2+1+1+1, 1+1+1+1+1, so 4.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int change(int amount, vector<int>& coins) {
        vector<unsigned int>dp(amount+1,0);
        dp[0]=1;
        // opposite direction of inner loop wrt 0/1 knapsack
        for(auto i:coins){
            for(int j=0;j<=amount;j++){
                if(j>=i){
                    dp[j]+=dp[j-i];
                }
            }
        }
        return dp[amount];
    }
};
```
</details>
