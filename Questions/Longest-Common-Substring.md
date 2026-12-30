# Longest Common Substring
[GeeksForGeeks](https://www.geeksforgeeks.org/problems/longest-common-substring1452/1) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** a substring has no gaps, so on a mismatch the length becomes 0 and not max of the neighbours.

<!-- used:start -->
**Used in**
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#no-gaps-allowed): No gaps allowed
<!-- used:end -->

## Statement
Find the length of the longest string which is a substring of both.

## Full logic
1. dp[i][j] = length of the common substring which **ends exactly at** i in s1 and j in s2.
2. Match: `1+dp[i-1][j-1]`.
3. No match: 0. In LCS we take the max of the neighbours, but that allows gaps, and with gaps it is a subsequence.
4. It can end anywhere, so the answer is the max over all the cells and not dp[n][m].

**Example:** ABCDGH and ACDGHR. CDGH ends at both, length 4.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int longestCommonSubstr(string& s1, string& s2) {
        vector<vector<int>>dp(s1.size()+1,vector<int>(s2.size()+1,0));
        int ans=0;
        for(int i=1;i<=s1.size();i++){
            for(int j=1;j<=s2.size();j++){
                if(s1[i-1]==s2[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];        
                }else{
                    dp[i][j]=0;
                }
                ans=max(ans,dp[i][j]);
            }
        }
        return ans;
    }
};
```
</details>
