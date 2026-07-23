# [Wildcard Matching](https://leetcode.com/problems/wildcard-matching/description/)  

>Given an input string (s) and a pattern (p), implement wildcard pattern matching with support for '?' and '*' where:  
'?' Matches any single character.
'*' Matches any sequence of characters (including the empty sequence).
The matching should cover the entire input string (not partial).

https://www.youtube.com/watch?v=ZmlQ3vgAOMo&list=PLgUwDviBIf0qUlt5H_kiKYaNSqJ81PMMY&index=36

![alt text](image-5.png)

>MATCHING WITH MUTLIPLE CHARACTERS IS SAME AS DELETING CHARACTER (ANALOGY)

>dp state is pattern till jth lenght matching with string till ith length

in case of  *  -> case ith index is first element in sequnce * match -> dp[i-1][j-1]
               -> case ith index doesnt match wwith * -> dp[i][j-1]
               -> case ith index with be added to continguous sequnce ending before it , matching wiht * -> dp[i-1][j]

                        => we need to take or of these

```cpp  
class Solution {
public:
    bool isMatch(string s, string p) {
        vector<vector<bool>>dp(s.size()+1,vector<bool>(p.size()+1,false));
        dp[0][0]=true;
        for(int i=1;i<=p.size();i++){
            if(p[i-1]=='*'){
                dp[0][i]=true;
            }else{
                break;
            }
        }
        for(int i=1;i<=s.size();i++){
            for(int j=1;j<=p.size();j++){
                if(p[j-1]=='*'){
                    dp[i][j]=dp[i-1][j-1] || dp[i-1][j] || dp[i][j-1];
                }else if(p[j-1]=='?'){
                    dp[i][j]=dp[i-1][j-1];
                }else{
                    if(s[i-1]==p[j-1]){
                        dp[i][j]=dp[i-1][j-1];
                    }else{
                        dp[i][j]=false;
                    }
                }
            }
        }
        return dp[s.size()][p.size()];
    }
};
```