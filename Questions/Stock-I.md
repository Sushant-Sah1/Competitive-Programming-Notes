# Best Time to Buy and Sell Stock
[LeetCode 121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** fix the selling day. Best buying day is the cheapest one before it.

<!-- used:start -->
**Used in**
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#best-buying-day-before-this-one): Best buying day before this one
<!-- used:end -->

## Statement
Buy on one day and sell on a later day, only once. Find the max profit, 0 if there is none.

## Full logic
1. If we sell on day i, we want the least price before it. So keep `prevmin`.
2. ans = max of prices[i]-prevmin.
3. prevmin includes today also, that only gives a profit of 0, so no problem.

**Example:** 7 1 5 3 6 4. Buy at 1, sell at 6. Answer 5.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int ans=0,prevmin=INT_MAX;
        for(auto i:prices){
            prevmin=min(prevmin,i);
            ans=max(ans,i-prevmin);
        }
        return ans;
    }
};
```
</details>
