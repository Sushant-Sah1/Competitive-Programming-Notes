# Longest Common Subsequence (length and printing)
[LeetCode 1143](https://leetcode.com/problems/longest-common-subsequence/description/), [Code360 (print)](https://www.naukri.com/code360/problems/print-longest-common-subsequence_8416383) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** compare the last characters. Match: take both and go back in both. No match: drop one of them.

<!-- used:start -->
**Used in**
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#compare-the-last-characters): Compare the last characters
<!-- used:end -->

## Statement
Given two strings, find the length of their longest common subsequence. In the printing version return the string.

## Full logic
1. dp[i][j] = LCS of the first i characters of s1 and the first j characters of s2.
2. **Match** (s1[i-1]==s2[j-1]): both are used, `1+dp[i-1][j-1]`.
3. **No match:** one of the two isn't needed, so `max(dp[i-1][j],dp[i][j-1])`.
4. Base case: with an empty string it is 0. That is why the size is n+1 and the characters are at i-1 and j-1.
5. Row i uses only row i-1, so two rows are enough if only the length is needed.

**Printing it**
1. Storing a string in every cell also works, but takes too much memory.
2. So store the direction for each cell (dpb): 0 = match, -1 = came from above, 1 = came from the left.
3. Start from (n,m) and follow the directions. On a match add the character. The string is built from the end, so reverse it.

**Example:** abcde and ace. Matches a, c, e. Length 3.

<details><summary><b>Code</b> (length)</summary>

```cpp
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        vector<vector<int>>dp(text1.size()+1,vector<int>(text2.size()+1,0));
        for(int i=1;i<=text1.size();i++){
            for(int j=1;j<=text2.size();j++){
                if(text1[i-1]==text2[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[text1.size()][text2.size()];
    }
};
```
</details>

<details><summary><b>Code</b> (printing)</summary>

```cpp
string findLCS(int n, int m,string &s1, string &s2){
    vector<vector<int>>dpb(n+1,vector<int>(m+1,-1)),dp(n+1,vector<int>(m+1,0));
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(s1[i-1]==s2[j-1]){
                dp[i][j]=1+dp[i-1][j-1];
                dpb[i][j]=0;
            }else{
                if(dp[i-1][j]>dp[i][j-1]){
                    dp[i][j]=dp[i-1][j];
                    dpb[i][j]=-1;
                }else{
                    dp[i][j]=dp[i][j-1];
                    dpb[i][j]=1;
                }
            }
        }
    }
    string ans="";
    int i=n,j=m;
    while(i>0 && j>0){
        if(dpb[i][j]==0){
            ans+=s1[i-1];
            i--;
            j--;
        }else if(dpb[i][j]==-1){
            i--;
        }else if(dpb[i][j]==1){
            j--;
        }
    }
    reverse(ans.begin(),ans.end());
    return ans;
}
```
</details>

<details><summary><b>Code</b> (printing, with a string in every cell)</summary>

```cpp
string findLCS(int n, int m,string &s1, string &s2){
    vector<vector<string>>dp(n+1,vector<string>(m+1,""));
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(s1[i-1]==s2[j-1]){
                string t="";
                t+=dp[i-1][j-1];
                t+=s1[i-1];
                dp[i][j]=t;
            }else{
                if(dp[i-1][j].size()>dp[i][j-1].size()){
                    dp[i][j]=dp[i-1][j];
                }else{
                    dp[i][j]=dp[i][j-1];
                }
            }
        }
    }
    return dp[n][m];
}
```
</details>
