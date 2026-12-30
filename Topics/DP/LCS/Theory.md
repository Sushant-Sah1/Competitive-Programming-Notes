# Longest Common Subsequence

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The longest string which is a subsequence of both strings. For abcde and ace it is ace, length 3.

## Thinking of the dp
dp[i][j] = answer for the first i characters of s1 and the first j characters of s2. Look only at the last character of both.

- **match:** `1+dp[i-1][j-1]`
- **no match:** `max(dp[i-1][j],dp[i][j-1])`, one of the two is dropped

Row 0 and column 0 are the empty string, so 0. That is why the characters are at i-1 and j-1.

## Template
```cpp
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
```

**Use case:** s1 = abc, s2 = ac

| | "" | a | c |
|---|---|---|---|
| "" | 0 | 0 | 0 |
| a | 0 | 1 | 1 |
| b | 0 | 1 | 1 |
| c | 0 | 1 | 2 |

Answer is the last cell, 2.

## Less space
Only the previous row is used, so keep two rows.
```cpp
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
```

## Print the LCS
Store the direction of each cell, and walk back from (n,m).

![walking back in the table](../../../images/lcs-walk.png)

```cpp
string findLCS(int n, int m,string &s1, string &s2){
    vector<vector<int>>dpb(n+1,vector<int>(m+1,-1)),dp(n+1,vector<int>(m+1,0));
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(s1[i-1]==s2[j-1]){
                dp[i][j]=1+dp[i-1][j-1];
                dpb[i][j]=0;   // match
            }else{
                if(dp[i-1][j]>dp[i][j-1]){
                    dp[i][j]=dp[i-1][j];
                    dpb[i][j]=-1;   // came from above
                }else{
                    dp[i][j]=dp[i][j-1];
                    dpb[i][j]=1;   // came from the left
                }
            }
        }
    }
    string ans="";
    int i=n,j=m;
    while(i>0 && j>0){
        if(dpb[i][j]==0){
            ans+=s1[i-1];
            i--;
            j--;
        }else if(dpb[i][j]==-1){
            i--;
        }else if(dpb[i][j]==1){
            j--;
        }
    }
    reverse(ans.begin(),ans.end());
    return ans;
}
```

## Formulas which come from it

| Need | Answer |
|---|---|
| longest palindromic subsequence (LPS) | LCS(s, reverse(s)) |
| insertions to make s a palindrome | n - LPS |
| insertions and deletions to turn s1 into s2 | n + m - 2*LCS |
| shortest string which has both | n + m - LCS |
| longest common **substring** | same match, but 0 when it doesn't match |

All of them say the same thing: **the LCS stays, everything else has to be paid for.**

## What to look for
- two strings (or one string and its reverse), and the order must stay
- n*m around 1e6 to 2.5e7

## Ideas and their questions
<!-- ideas:start -->
- [Compare the last characters](Questions.md#compare-the-last-characters): Longest Common Subsequence (length and printing)
- [No gaps allowed](Questions.md#no-gaps-allowed): Longest Common Substring
- [Palindrome = same as its reverse](Questions.md#palindrome--same-as-its-reverse): Longest Palindromic Subsequence, Minimum Insertion Steps to Make a String Palindrome
- [The LCS stays, pay for the rest](Questions.md#the-lcs-stays-pay-for-the-rest): Minimum Number of Deletions and Insertions, Shortest Common Supersequence, Minimum Insertion Steps to Make a String Palindrome
<!-- ideas:end -->
