# [Minimum number of deletions and insertions](https://www.geeksforgeeks.org/problems/minimum-number-of-deletions-and-insertions0209/1)  



## NOTE VERY IMPOERANT MAKING 2 STRINGS S1 AND S2 EQUAL <mark>WITH INSERTIONS ONLY</mark> , OPERATIONS FOR REQUIRED IS LEN(S1)+LEN(S2)-2*LCS(S1,S2);
## IN THIS CASE I AM FINDING MINIMUM OPERATIONS TO MAKE REV(S)==S WHICH IS N+N-LCS(S,REV(S)) =2*N-2*LPS

## ALSO NOTE AS PER METHOD 1 , WE ONLY LEN(S)-LPS TO GET ANSWER. HENCE DIVIDE BY 2

> MAIN LOGIC BEHIND MIN OPERATIONS TO MAKE S1==S2 IS [FOR INSERTIONS ONLY] Every character not part of the LCS in s needs a matching insertion in t, and every character not part of the LCS in t needs a matching insertion in s.

-  in case of deletion also, we will just delete elements not in lcs , so same thing.

> in case of replacement things get different


```cpp
class Solution {

  public:
    int minOperations(string &s1, string &s2) {
        // Your code goes here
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



> METHOD 2


>Given two strings s1 and s2. The task is to remove or insert the minimum number of characters from/in s1 to transform it into s2. It could be possible that the same character needs to be removed from one point of s1 and inserted into another point.

>dp state is minimum number of operations to make s1 till ith indx equal to s2 till jth indx 
```cpp  
class Solution {

  public:
    int minOperations(string &s1, string &s2) {
        // Your code goes here
        vector<vector<int>>dp(s1.size()+1,vector<int>(s2.size()+1,0));
        // no element in s2 , delete everything in s1
        for(int i=1;i<=s1.size();i++){
            dp[i][0]=i;
        }
        // no element in s1 , insert everything in s1
        for(int i=1;i<=s2.size();i++){
            dp[0][i]=i;
        }
        for(int i=1;i<=s1.size();i++){
            for(int j=1;j<=s2.size();j++){
                if(s1[i-1]==s2[j-1]){
                    // match then same as before(minimum number of operations to till ith and jth)
                    dp[i][j]=dp[i-1][j-1];
                }else{
                    // not match then minimum of delete from s1 or insert in s1(ith should be then same as (j-1)th);
                    dp[i][j]=1+min(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[s1.size()][s2.size()];
    }
};
```


