# Best Time to Buy and Sell Stock II
[LeetCode 122](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** only two states, holding a stock or not. This is the base of all the stock questions.

<!-- used:start -->
**Used in**
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#holding-or-not-holding): Holding or not holding
<!-- used:end -->

## Statement
Buy and sell as many times as you want, but hold at most one stock. Find the max profit.

## Full logic
**With dp**
1. cb[i] = max money after day i if we are **holding** a stock.
2. cs[i] = max money after day i if we are **not holding**.
3. Each day:
    - buy today or keep holding: `cb[i]=max(cb[i-1],cs[i-1]-price)`
    - sell today or do nothing: `cs[i]=max(cs[i-1],cb[i-1]+price)`
4. Start: cs[0]=0, and holding is not possible, so a very small number.
5. Answer cs[n], as holding a stock at the end is never better.

**With greedy**

![working](../images/stock-2.jpg)

- while the price increases, don't sell. Selling in between and buying again gives nothing extra.
- when the price drops, sell on the previous day and buy at the dropped price. That drop is the extra profit.
- so the answer is the sum of all the increasing parts

**Example:** 7 1 5 3 6 4. (5-1)+(6-3) = 7.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        vector<int>cs(n+1,-1e9),cb(n+1,-1e9);
        cs[0]=0;
        for(int i=1;i<=n;i++){
            cb[i]=max(cb[i-1],-prices[i-1]+cs[i-1]);
            cs[i]=max(cs[i-1],prices[i-1]+cb[i-1]);
        }
        return cs[n];
    }
};
```
</details>

<details><summary><b>Code</b> (greedy)</summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int ans=0,b=prices[0],prev=prices[0];
        for(int i=1;i<prices.size();i++){
            if(prices[i]>=prev){
                prev=prices[i];
            }else{
                ans+=prev-b;
                b=prices[i];
                prev=prices[i];
            }
        }
        ans+=prev-b;
        return ans;
    }
};
```
</details>
