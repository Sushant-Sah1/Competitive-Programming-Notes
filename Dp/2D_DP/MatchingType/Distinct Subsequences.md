# [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/description/)  


> dp state is dp[i][j] , all subsequces from 0 to i in s1 , count of subsequnces equal to 0 to j in s2

>Given two strings s and t, return the number of distinct subsequences of s which equals t.   
The test cases are generated so that the answer fits on a 32-bit signed integer.

![alt text](image-2.png)

```cpp  
class Solution {
public:
    int numDistinct(string s, string t) {
        vector<vector<unsigned int>>dp(t.size()+1,vector<unsigned int>(s.size()+1,0));
        for(unsigned int i=0;i<=s.size();i++){
            dp[0][i]=1;
        }
        for(unsigned int i=1;i<=t.size();i++){
            for(unsigned int j=1;j<=s.size();j++){
                if(t[i-1]==s[j-1]){
                    dp[i][j]=dp[i-1][j-1];
                }
                dp[i][j]+=dp[i][j-1];
            }
        }
        // for(auto i:dp){
        //     for(auto j:i){
        //         cout<<j<<' ';
        //     }
        //     cout<<endl;
        // }
        return dp[t.size()][s.size()];
    }
};
```

> for space optimization to 1 1d array we wanna loop i>s.size && j>t.size() (change dp accordingly).

## we can only trnasform 2d dp into 1 1d array when we have something like this 
![alt text](image-3.png)