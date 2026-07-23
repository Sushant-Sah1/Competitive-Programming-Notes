# [Edit Distance](https://leetcode.com/problems/edit-distance/description/)  

>Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.
You have the following three operations permitted on a word:
Insert a character
Delete a character
Replace a character

>dp state is minimum number of operations to make word1 till ith indx equal to word2     till jth indx 
```cpp  
class Solution {
public:
    int minDistance(string word1, string word2) {
        vector<vector<int>>dp(word1.size()+1,vector<int>(word2.size()+1,0));
        for(int i=0;i<=word1.size();i++){
            dp[i][0]=i;
        }
        for(int i=0;i<=word2.size();i++){
            dp[0][i]=i;
        }
        for(int i=1;i<=word1.size();i++){
            for(int j=1;j<=word2.size();j++){
                if(word1[i-1]==word2[j-1]){
                    dp[i][j]=dp[i-1][j-1];
                }else{
                    // dp[i-1][j] && dp[i][j-1]> are same for inserting or deleting and we take minimum of them
                    // replace then ith equal to jth and compare i-1th and j-1th
                    dp[i][j]=1+min(dp[i-1][j-1],min(dp[i][j-1],dp[i][j-1]));
                }
            }
        }
        return dp[word1.size()][word2.size()];
    }
};
```