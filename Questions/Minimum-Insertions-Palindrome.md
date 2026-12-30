# Minimum Insertion Steps to Make a String Palindrome
[LeetCode 1312](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** keep the longest palindromic subsequence as it is. Every other character needs one partner. Answer = n - LPS.

<!-- used:start -->
**Used in**
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#palindrome--same-as-its-reverse): Palindrome = same as its reverse
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#the-lcs-stays-pay-for-the-rest): The LCS stays, pay for the rest
<!-- used:end -->

## Statement
In one step insert any character anywhere. Find the least steps to make s a palindrome.

## Full logic
1. The part which is already a palindrome must stay untouched. The bigger it is, the fewer are left.
2. Each character outside of it needs a copy of itself on the mirror side. One insertion each.
3. So the answer is n - LPS(s), and LPS is the LCS of s and reverse(s).

![drawing](../images/min-insertions-1.png)

a, a, a is the palindrome which stays. The boxed ones get their mirror image inserted.

**Connection with making two strings equal:** with only insertions, making s1 and s2 equal needs len(s1)+len(s2)-2*LCS. Here both are s and reverse(s), so it is 2n-2*LPS. That inserts in both of them, but it is the same string, so divide by 2 and it is again n-LPS.

**Example:** mbadm. LPS = mbm (3), so 5-3=2. Result mbdadbm.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int minInsertions(string s) {
        int n=s.size();
        string t=s;
        reverse(t.begin(),t.end());
        vector<vector<int>>dp(n+1,vector<int>(n+1,0));
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                if(s[i-1]==t[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return n-dp[n][n];
    }
};
```
</details>
