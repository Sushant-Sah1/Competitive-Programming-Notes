# [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/description/)  

>Given two strings text1 and text2, return the length of their longest common subsequence. If there is no common subsequence, return 0.   
A subsequence of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.   
For example, "ace" is a subsequence of "abcde".
A common subsequence of two strings is a subsequence that is common to both strings.



>we do comparisions charaterwse. if we get s1[i]==s2[j], then we can say we found common substring of lenght 1 ,the longest common substring is now 1+dp(i-1,j-1);(add of the previous lsc)  [MATCH CONDITION]  
else if s1[i]!=s2[j] , then ans will be 0 +max(f(i-1,j),f(i,j-1))  [NOT MATCH CONDITION]

- dp[i][j] -> till tih index of first string and jth index of second string , maximum lenght of longest common subsequence


```cpp  
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        vector<vector<int>>dp(text1.size()+1,vector<int>(text2.size()+1,0));
        // base case // lsc of(empty,text2 any lenght)=0  // lsc of(text1 any lenght,empty)=0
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

>space optimization
```cpp  
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        // vector<vector<int>>dp(text1.size()+1,vector<int>(text2.size()+1,0));
        vector<int>dp(text2.size()+1,0);
        for(int i=1;i<=text1.size();i++){
            vector<int>temp(text2.size()+1,0);
            for(int j=1;j<=text2.size();j++){
                if(text1[i-1]==text2[j-1]){
                    temp[j]=1+dp[j-1];
                }else{
                    temp[j]=max(dp[j],temp[j-1]);
                }
            }
            dp=temp;
        }
        return dp[text2.size()];
    }
};
```
