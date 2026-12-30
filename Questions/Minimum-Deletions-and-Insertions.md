# Minimum Number of Deletions and Insertions
[GeeksForGeeks](https://www.geeksforgeeks.org/problems/minimum-number-of-deletions-and-insertions0209/1) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** the LCS stays. Delete the rest of s1, insert the rest of s2. Answer = n + m - 2*LCS.

<!-- used:start -->
**Used in**
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#the-lcs-stays-pay-for-the-rest): The LCS stays, pay for the rest
<!-- used:end -->

## Statement
Convert s1 to s2 by deleting or inserting characters. Find the least number of operations.

## Full logic
1. The characters which stay are common to both and in the same order, so they are a common subsequence. Keep the longest one.
2. The other n-LCS characters of s1 are deleted.
3. The other m-LCS characters of s2 are inserted.
4. Total n+m-2*LCS.

**Directly with dp:** dp[i][j] = least operations to turn the first i of s1 into the first j of s2.
- match: dp[i-1][j-1]
- no match: `1+min(dp[i-1][j],dp[i][j-1])`, delete from s1 or insert in s1
- base: dp[i][0]=i (delete all), dp[0][j]=j (insert all)

If replacing is also allowed, this formula doesn't work anymore. That is [Edit Distance](Edit-Distance.md).

**Example:** heap to pea. LCS = ea, so 4+3-4=3. Delete h and p, insert p.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int minOperations(string &s1, string &s2) {
        int n=s1.size(),m=s2.size();
        vector<vector<int>>dp(n+1,vector<int>(m+1,0));
        for(int i=1;i<=n;i++){
            for(int j=1;j<=m;j++){
                if(s1[i-1]==s2[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return n+m-2*dp[n][m];
    }
};
```
</details>

<details><summary><b>Code</b> (directly with dp)</summary>

```cpp
class Solution {
  public:
    int minOperations(string &s1, string &s2) {
        vector<vector<int>>dp(s1.size()+1,vector<int>(s2.size()+1,0));
        for(int i=1;i<=s1.size();i++){
            dp[i][0]=i;
        }
        for(int i=1;i<=s2.size();i++){
            dp[0][i]=i;
        }
        for(int i=1;i<=s1.size();i++){
            for(int j=1;j<=s2.size();j++){
                if(s1[i-1]==s2[j-1]){
                    dp[i][j]=dp[i-1][j-1];
                }else{
                    dp[i][j]=1+min(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[s1.size()][s2.size()];
    }
};
```
</details>
