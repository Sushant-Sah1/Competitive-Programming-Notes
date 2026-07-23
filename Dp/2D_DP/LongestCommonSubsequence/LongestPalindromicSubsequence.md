# [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/description/)  

>Given a string s, find the longest palindromic subsequence's length in s.
A subsequence is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.


>a palindrom is a number in which reverse of it is equal , for check and calculating we often use the fact that it is symmetric  ..l...r.. => s[l]==s[r], use this  

>this question isnt 1d dp as we cant really check which element ith indx equals and what is count and all , so we make use of above point and make it 2d dp.  

>we define subproblem as the f(l,r) such that it represent lenght of longest palindromic subsequence may or may not include l,r index. 


>here i is indx behind j .

>match s[j]==s[i] -> d[i][j]=2+dp[i+1][j-1] IF I!=J ELSE dp[i][j]=1;  

>umatch dp[i][j]=max(dp[i-1][j],dp[i][j-1])    because dp[i][j] is lenght of maximum plaindromic subsequence , we need to which involes all subsequences within rnage of indexes i to j.  

>answer is dp[1][n]  =>inludes indexes(0..s.size()-1)not anything else, just longest palindromic subsequence of entrire string   

```cpp  
class Solution {
public:
    int longestPalindromeSubseq(string s) {
        int n=s.size();
        vector<vector<int>>dp(n+1,vector<int>(n+1,0));
        for(int i=n;i>=1;i--){
            for(int j=i;j<=n;j++){
                if(s[i-1]==s[j-1]){
                    if(i==j){
                        dp[i][j]=1;
                    }else{
                        dp[i][j]=2+dp[i+1][j-1];
                    }
                }else{
                    dp[i][j]=max(dp[i+1][j],dp[i][j-1]);
                }
            }
        }
        return dp[1][n];
    }
};
```
    

>METHOD 2  (easiest)
 
> as palidrome is same in reverse order, take the reverse of the string and on these 2 string find lcs
- because a sequence is palindrome if reversing it ,still keep the sequence same.

```cpp  
class Solution {
public:
    int longestPalindromeSubseq(string s) {
        vector<vector<int>>dp(s.size()+1,vector<int>(s.size()+1,0));
        string t=s;
        reverse(t.begin(),t.end());
        // cout<<s<<' '<<t<<endl; 
        for(int i=1;i<=s.size();i++){
            for(int j=1;j<=s.size();j++){
                if(s[i-1]==t[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[s.size()][s.size()];
    }
};
```