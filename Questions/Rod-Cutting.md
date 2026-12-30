# Rod Cutting
[GeeksforGeeks](https://www.geeksforgeeks.org/problems/rod-cutting0840/1) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** same as complete knapsack. Weight = length of the piece, value = its price, capacity = length of the rod.

<!-- used:start -->
**Used in**
- [DP / Knapsack](../Topics/DP/Knapsack/Questions.md#infinite-supply-stay-on-the-same-item): Infinite supply, stay on the same item
<!-- used:end -->

## Statement
Rod of length n, and price[i] is the price of a piece of length i. Cut it to get the maximum total price.

## Full logic
1. Pieces of the same length can be cut many times, so every item has infinite supply: complete knapsack.
2. dp[i][j] = maximum price for length j using pieces of length 1 to i.
    - don't cut a piece of length i: dp[i-1][j]
    - cut one: price[i-1]+dp[i][j-i]. Stay on i, as it can be cut again.
3. Answer is dp[n][n].

**Example:** prices 1 5 8 9 for length 1 to 4. Best for 4 is 2+2 = 5+5 = 10, better than selling it as one piece (9).

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int cutRod(vector<int> &price) {
        vector<vector<int>>dp(price.size()+1,vector<int>(price.size()+1,0));
        for(int i=1;i<=price.size();i++){
            for(int j=1;j<=price.size();j++){
                dp[i][j]=dp[i-1][j];
                if(j>=i){
                    dp[i][j]=max(dp[i][j],price[i-1]+dp[i][j-i]);
                }
            }
        }
        return dp[price.size()][price.size()];
    }
};
```
</details>
