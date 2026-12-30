# Longest Common Subsequence

- match: `1+dp[i-1][j-1]`
- not match: `max(dp[i-1][j],dp[i][j-1])`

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

## Space optimised
```cpp
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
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
