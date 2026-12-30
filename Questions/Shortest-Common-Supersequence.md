# Shortest Common Supersequence
[LeetCode 1092](https://leetcode.com/problems/shortest-common-supersequence/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** write the LCS once, and put everything else from both strings around it in order.

<!-- used:start -->
**Used in**
- [DP / Longest Common Subsequence](../Topics/DP/LCS/Questions.md#the-lcs-stays-pay-for-the-rest): The LCS stays, pay for the rest
<!-- used:end -->

## Statement
Return the shortest string which has both str1 and str2 as subsequences.

## Full logic
1. Common characters should be written only once. The most we can share is the LCS, so the length is n+m-LCS.
2. Find the LCS string.
3. Go through it. Before each LCS character, first add the characters of str1 which come before it, then the ones of str2, then the character itself once.
4. At the end add what is left in both.
5. The order inside each string stays the same, so both are subsequences.

**Example:** abac and cab. LCS = ab. Before a: nothing from str1, c from str2. Then a, b. Left: ac from str1. Result cabac.

## What went wrong
Keeping the whole supersequence string in every dp cell gives MLE. Find the LCS first and build the answer only once at the end.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    string findLCS(string& s1,string& s2){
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
        string ans="";
        int i=n,j=m;
        while(i>0 && j>0){
            if(s1[i-1]==s2[j-1]){
                ans+=s1[i-1];
                i--;
                j--;
            }else if(dp[i-1][j]>dp[i][j-1]){
                i--;
            }else{
                j--;
            }
        }
        reverse(ans.begin(),ans.end());
        return ans;
    }
    string shortestCommonSupersequence(string str1, string str2) {
        string lcs=findLCS(str1,str2);
        string ans="";
        int i=0,j=0;
        for(auto c:lcs){
            // the ones not in lcs come first, from both strings
            while(str1[i]!=c){
                ans+=str1[i];
                i++;
            }
            while(str2[j]!=c){
                ans+=str2[j];
                j++;
            }
            ans+=c;
            i++;
            j++;
        }
        while(i<str1.size()){
            ans+=str1[i];
            i++;
        }
        while(j<str2.size()){
            ans+=str2[j];
            j++;
        }
        return ans;
    }
};
```
</details>
