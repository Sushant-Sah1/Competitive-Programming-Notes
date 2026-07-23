# [Longest Common Substring](https://www.geeksforgeeks.org/problems/longest-common-substring1452/1)  

>You are given two strings s1 and s2. Your task is to find the length of the longest common substring among the given strings.

>HERE THE DP STATE AT I,J IS THE <mark>LENGHT OF SUBSTRING ENDING AT I,J</mark>>  

>dp[i][j]=max(dp[i-1][j],dp[i][j-1]) includes all segments which are counted(earlier as equal), hence there will be a case where gap between the counted string , hence making subsequence
```cpp  
class Solution {
  public:
    int longestCommonSubstr(string& s1, string& s2) {
        // your code here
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
    