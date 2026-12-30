# Longest Palindromic Subsequence
[LeetCode 516](https://leetcode.com/problems/longest-palindromic-subsequence/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** a palindrome is the same when reversed. So it is the LCS of s and its reverse.

<!-- used:start -->
**Used in**
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#palindrome--same-as-its-reverse): Palindrome = same as its reverse
<!-- used:end -->

## Statement
Find the length of the longest subsequence of s which is a palindrome.

## Full logic
**Way 1 (easiest): LCS with the reverse**
1. A palindrome reads the same from both sides. So it is a subsequence of s and also of reverse(s).
2. LPS = LCS(s, reverse(s)).

**Way 2: directly on l and r**
1. dp[i][j] = LPS inside the part from i to j. It may or may not use i and j.
2. s[i]==s[j]: both ends match, `2+dp[i+1][j-1]`. If i==j it is a single one, so 1.
3. Not equal: drop one end, `max(dp[i+1][j],dp[i][j-1])`.
4. dp[i] needs dp[i+1], so i goes from the end to the start.

It can't be 1D, because with only one index we don't know what the other end is.

**Example:** bbbab. bbbb, length 4.

<details><summary><b>Code</b> (LCS with the reverse)</summary>

```cpp
class Solution {
public:
    int longestPalindromeSubseq(string s) {
        vector<vector<int>>dp(s.size()+1,vector<int>(s.size()+1,0));
        string t=s;
        reverse(t.begin(),t.end());
        for(int i=1;i<=s.size();i++){
            for(int j=1;j<=s.size();j++){
                if(s[i-1]==t[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[s.size()][s.size()];
    }
};
```
</details>

<details><summary><b>Code</b> (on l and r)</summary>

```cpp
class Solution {
public:
    int longestPalindromeSubseq(string s) {
        int n=s.size();
        vector<vector<int>>dp(n+1,vector<int>(n+1,0));
        for(int i=n;i>=1;i--){
            for(int j=i;j<=n;j++){
                if(s[i-1]==s[j-1]){
                    if(i==j){
                        dp[i][j]=1;
                    }else{
                        dp[i][j]=2+dp[i+1][j-1];
                    }
                }else{
                    dp[i][j]=max(dp[i+1][j],dp[i][j-1]);
                }
            }
        }
        return dp[1][n];
    }
};
```
</details>
