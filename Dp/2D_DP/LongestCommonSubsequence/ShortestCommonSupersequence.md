# [Shortest Common Supersequence ](https://leetcode.com/problems/shortest-common-supersequence/description/)  



### note that another method like other editing things is , find lcs and maintain lcs in the answer string and insert rest in order.
> then the lenght of answer= n+m-lcs(s1,s2).


















>Given two strings str1 and str2, return the shortest string that has both str1 and str2 as subsequences. If there are multiple valid strings, return any of them.

A string s is a subsequence of string t if deleting some number of characters from t (possibly 0) results in the string s.


>no space optimization raw dp tabulation
```cpp  
class Solution {
public:
    string shortestCommonSupersequence(string str1, string str2) {
        vector<vector<string>>dp(str1.size()+1,vector<string>(str2.size()+1,""));
        for(int i=1;i<=str1.size();i++){
            dp[i][0]=dp[i-1][0]+str1[i-1];
        }
        for(int i=1;i<=str2.size();i++){
            dp[0][i]=dp[0][i-1]+str2[i-1];
        }
        for(int i=1;i<=str1.size();i++){
            for(int j=1;j<=str2.size();j++){
                if(str1[i-1]==str2[j-1]){
                    dp[i][j]=dp[i-1][j-1]+str1[i-1];
                }else{
                    // either need to add element for both of them
                    // or add element for str1 to supersequnce with str[i-1][j]
                    // or add element for str2 to supersequnce with str[i][j-1]
                    string temp=dp[i-1][j-1]+str1[i-1];
                    temp+=str2[j-1];
                    if(temp.size()>1+dp[i-1][j].size()){
                        temp=dp[i-1][j]+str1[i-1];
                    }else if(temp.size()>1+dp[i][j-1].size()){
                        temp=dp[i][j-1]+str2[j-1];
                    }
                    dp[i][j]=temp;
                }
            }
        }
        // for(auto i:dp){
        //     for(auto j:i){
        //         cout<<j<<' ';
        //     }
        //     cout<<endl;
        // }
        return dp[str1.size()][str2.size()];
    }
};
```

>space optimization
```cpp  
class Solution {
public:
    string shortestCommonSupersequence(string str1, string str2) {
        // vector<vector<string>>dp(str1.size()+1,vector<string>(str2.size()+1,""));
        vector<string>dp(str2.size()+1,"");
        // for(int i=1;i<=str1.size();i++){
        //     dp[i][0]=dp[i-1][0]+str1[i-1];
        // }
        for(int i=1;i<=str2.size();i++){
            dp[i]=dp[i-1]+str2[i-1];
        }
        for(int i=1;i<=str1.size();i++){
            vector<string>cur(str2.size()+1,"");
            cur[0]=dp[0]+str1[i-1];
            for(int j=1;j<=str2.size();j++){
                if(str1[i-1]==str2[j-1]){
                    cur[j]=dp[j-1]+str1[i-1];
                }else{
                    // either need to add element for both of them
                    // or add element for str1 to supersequnce with str[i-1][j]
                    // or add element for str2 to supersequnce with str[i][j-1]
                    if(((2+dp[j-1].size())<=(1+dp[j].size())) && ((2+dp[j-1].size())<=(1+cur[j-1].size()))){
                        cur[j]=dp[j-1]+str1[i-1];
                        cur[j]+=str2[j-1];
                    }else if((1+dp[j].size())<=(2+dp[j-1].size()) && ((1+dp[j].size()))<=(1+cur[j-1].size())){
                        cur[j]=dp[j]+str1[i-1];
                    }else if((1+cur[j-1].size())<=(2+dp[j-1].size()) && ((1+dp[j].size()))>=(1+cur[j-1].size())){
                        cur[j]=cur[j-1]+str2[j-1];
                    }
                }
            }
            dp=cur;
        }
        // for(auto i:dp){
        //     for(auto j:i){
        //         cout<<j<<' ';
        //     }
        //     cout<<endl;
        // }
        return dp[str2.size()];
    }
};
```

>USING LCS, LCS MUST BE TAKEN ONCE AND OTHER BE TAKEN FOR EACH STRING, ORDER FOR BOTH STRINGS MUST BE MAINTAINED

>FINAL SOLUTION NO MLE
```cpp  
class Solution {
public:
    string shortestCommonSupersequence(string str1, string str2) {
        vector<string>dp(str2.size()+1,"");
        // find lcs
        for(int i=1;i<=str1.size();i++){
            vector<string>cur(str2.size()+1,"");
            for(int j=1;j<=str2.size();j++){
                if(str1[i-1]==str2[j-1]){
                    cur[j]=dp[j-1]+str1[i-1];
                }else{
                    if(cur[j-1].size()>dp[j].size()){
                        cur[j]=cur[j-1];
                    }else{
                        cur[j]=dp[j];
                    }
                }
            }
            dp=cur;
        }
        // add elements not there

        string ans=dp[str2.size()];
        vector<string>mis1;
        int indx=0,indxlsc=0;
        string prev="";
        while(indx<str1.size()){
            if(str1[indx]==ans[indxlsc]){
                mis1.push_back(prev);
                prev="";
                indxlsc++;
            }else{
                prev+=str1[indx];
            }
            indx++;
        }
        mis1.push_back(prev);
        vector<string>mis2;
        indx=0,indxlsc=0;
        prev="";
        while(indx<str2.size()){
            if(str2[indx]==ans[indxlsc]){
                mis2.push_back(prev);
                prev="";
                indxlsc++;
            }else{
                prev+=str2[indx];
            }
            indx++;
        }
        mis2.push_back(prev);
        indx=1;
        string fin=mis1[0]+mis2[0];
        for(int i=0;i<ans.size();i++){
            fin+=ans[i];
            fin+=mis1[i+1]+mis2[i+1];
        }
        return fin;
    }
};
```
