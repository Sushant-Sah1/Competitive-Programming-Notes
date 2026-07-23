# [Longest String Chain](https://leetcode.com/problems/longest-string-chain/description/)  

>You are given an array of words where each word consists of lowercase English letters.  
wordA is a predecessor of wordB if and only if we can insert exactly one letter anywhere in wordA without changing the order of the other characters to make it equal to wordB.  
For example, "abc" is a predecessor of "abac", while "cba" is not a predecessor of "bcad".
A word chain is a sequence of words [word1, word2, ..., wordk] with k >= 1, where word1 is a predecessor of word2, word2 is a predecessor of word3, and so on. A single word is trivially a word chain with k == 1.  
Return the length of the longest possible word chain with words chosen from the given list of words.


>using lcs
```cpp  
class Solution {
public:
    int lcs(string s1,string s2){
        vector<vector<int>>dp(s1.size()+1,vector<int>(s2.size()+1));
        for(int i=1;i<=s1.size();i++){
            for(int j=1;j<=s2.size();j++){
                if(s1[i-1]==s2[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[s1.size()][s2.size()];
    }
    static bool cmp(string s1,string s2){
        return s1.size()<s2.size();
    }
    int longestStrChain(vector<string>& words) {
        sort(words.begin(),words.end(),cmp);
        vector<int>val(words.size(),0);
        int ans=0;
        for(int i=0;i<words.size();i++){
            int cur=0;
            for(int j=0;j<i;j++){
                if(words[i].size()-words[j].size()==1){
                    if(lcs(words[i],words[j])==words[j].size() && cur<val[j]){
                        cur=val[j];
                    }
                }
            }
            val[i]=cur+1;
            ans=max(ans,val[i]);
        }
        return ans;
    }
};
```

>optimizing as we need to remove only 1 character from bigger string as see if it is same as smaller one to check predecessor 
```cpp  
class Solution {
public:
    bool f(string s1,string s2){
        string bef=s1,after="";
        for(int i=s1.size()-1;i>=0;i--){
            char c=bef.back();
            bef.pop_back();
            if(s2==bef+after){
                return true;
            }
            after=c+after;
        }
        return false;
    }
    static bool cmp(string s1,string s2){
        return s1.size()<s2.size();
    }
    int longestStrChain(vector<string>& words) {
        sort(words.begin(),words.end(),cmp);
        vector<int>val(words.size(),0);
        int ans=0;
        for(int i=0;i<words.size();i++){
            int cur=0;
            for(int j=0;j<i;j++){
                if(words[i].size()-words[j].size()==1){
                    if(f(words[i],words[j]) && cur<val[j]){
                        cur=val[j];
                    }
                }
            }
            val[i]=cur+1;
            ans=max(ans,val[i]);
        }
        return ans;
    }
};
```
>way better using pointers
```cpp  
class Solution {
public:
    bool f(string s1,string s2){
        int t=0,i=0,j=0;
        while(i<s1.size() && j<s2.size()){
            if(s1[i]==s2[j]){
                i++;j++;
            }else{
                i++;
                t++;
            }
        }
        return t==1 || t==0;
    }
    static bool cmp(string s1,string s2){
        return s1.size()<s2.size();
    }
    int longestStrChain(vector<string>& words) {
        sort(words.begin(),words.end(),cmp);
        vector<int>val(words.size(),0);
        int ans=0;
        for(int i=0;i<words.size();i++){
            int cur=0;
            for(int j=0;j<i;j++){
                if(words[i].size()-words[j].size()==1){
                    if(f(words[i],words[j]) && cur<val[j]){
                        cur=val[j];
                    }
                }
            }
            val[i]=cur+1;
            ans=max(ans,val[i]);
        }
        // for(auto i:words){
        //     cout<<i<<' ';
        // }
        // cout<<endl;
        // for(auto i:val){
        //     cout<<i<<' ';
        // }
        return ans;
    }
};
```