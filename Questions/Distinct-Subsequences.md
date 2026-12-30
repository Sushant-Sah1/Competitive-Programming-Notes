# Distinct Subsequences
[LeetCode 115](https://leetcode.com/problems/distinct-subsequences/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** counting, so add both choices: use this character of s for t[i], or don't use it.

<!-- used:start -->
**Used in**
- [DP / Matching Two Strings](../Topics/DP/Matching/Questions.md#count-the-ways): Count the ways
<!-- used:end -->

## Statement
Count how many subsequences of s are equal to t.

## Full logic
1. dp[i][j] = number of ways to make the first i characters of t from the first j characters of s.
2. In every case the ways which don't use s[j] are there: `dp[i][j-1]`.
3. If t[i]==s[j], we can also use it: add `dp[i-1][j-1]`.
4. Base: dp[0][j]=1, the empty string is a subsequence once. dp[i][0]=0 for i>0.

![working](../images/distinct-1.jpg)

**Why dp[i][j-1] is always included:** dp[i-1][j-1] counts only the ways which end exactly at j. The ones which ended earlier must also be carried.

**Example:** s=rabbbit, t=rabbit. One of the 3 b's is left out, so 3 ways.

## Less space
In 2D, the cell needs the previous row and the current row. If s is made the outer loop, both values come from the previous row (same place and the one before it). Then one array is enough, with the loop on t from the back.

![when one array is enough](../images/distinct-2.png)

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int numDistinct(string s, string t) {
        vector<vector<unsigned int>>dp(t.size()+1,vector<unsigned int>(s.size()+1,0));
        for(unsigned int i=0;i<=s.size();i++){
            dp[0][i]=1;
        }
        for(unsigned int i=1;i<=t.size();i++){
            for(unsigned int j=1;j<=s.size();j++){
                if(t[i-1]==s[j-1]){
                    dp[i][j]=dp[i-1][j-1];
                }
                dp[i][j]+=dp[i][j-1];
            }
        }
        return dp[t.size()][s.size()];
    }
};
```
</details>
