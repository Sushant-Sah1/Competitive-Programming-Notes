# [Minimum Insertion Steps to Make a String Palindrome](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/description/)  

>Given a string s. In one step you can insert any character at any index of the string.  
Return the minimum number of steps to make s palindrome.  
A Palindrome String is one that reads the same backward as well as forward.


### very similar to question , minimum operations to convert string a to b but with inly insertion operation
- now palindrome is a sequence which is same as that in normal sequence and reverse sequnce .
- so we just need to convert this string equal to its reverse sequence


>METHOD 1

>find the longest palidromic subsequence and answer is total lenght-longest palindromic subsequrnce

>because if we find the longest palindrome , we add other elements to it to satisfy non palindromic elements making it all the final palindrome . WE MUST KEEP PALINDROMIC PROTION INTACT .
![alt text](image.png)


```cpp
class Solution {
public:
    int minInsertions(string s) {
        // use the fatc that , keep lps intake and insert the rest of elements , in mirror image like form {insert each element once}
        int n=s.size();
        string t=s;
        reverse(t.begin(),t.end());
        vector<vector<int>>dp(n+1,vector<int>(n+1,0));
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                if(s[i-1]==t[j-1]){
                    dp[i][j]=1+dp[i-1][j-1];
                }else{
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return n-dp[n][n];
    }
};
```



>METHOD 2

- because here not specifying where to insert element.

## NOTE VERY IMPOERANT MAKING 2 STRINGS S1 AND S2 EQUAL <mark>WITH INSERTIONS ONLY</mark> , OPERATIONS FOR REQUIRED IS LEN(S1)+LEN(S2)-2*LCS(S1,S2);
## IN THIS CASE I AM FINDING MINIMUM OPERATIONS TO MAKE REV(S)==S WHICH IS N+N-LCS(S,REV(S)) =2*N-2*LPS

## ALSO NOTE AS PER METHOD 1 , WE ONLY LEN(S)-LPS TO GET ANSWER. HENCE DIVIDE BY 2

> MAIN LOGIC BEHIND MIN OPERATIONS TO MAKE S1==S2 IS [FOR INSERTIONS ONLY] Every character not part of the LCS in s needs a matching insertion in t, and every character not part of the LCS in t needs a matching insertion in s.

```cpp
class Solution {
public:
    int minInsertions(string s) {
        int n=s.size();
        string t=s;
        reverse(t.begin(),t.end());
        // note palindrome is number same as it is with its reverse , so finding minimum steps to make this string equal to its reverse works
        vector<vector<int>>dp(n+1,vector<int>(n+1,-1));
        // dp[i][j] states minimum operations to make s1==s2 
        for(int i=0;i<=n;i++){
            dp[i][0]=i;
            dp[0][i]=i;
        }
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                if(s[i-1]==t[j-1]){
                    dp[i][j]=dp[i-1][j-1];
                }else{
                    // insert 1 char for s in end minimum ops to make s[i-1] equal to t[j]
                    // or
                    // insert 1 char for t in end minimum ops to make s[i] equal to t[j-1]
                    dp[i][j]=1+min(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[n][n]/2;
    }
};
```

> METHOD 3

- dp state is at i,j including i and j what is the minimum number of insertions to make it palindrome

- base case here is at i==j , mininsertion =0

- is match s[i]==s[j] then answer is same is dp[i-1][j+1] 

- else is not match , we either see if one of them makes palindrome with previous element (minimum of either of them) and other we increase answer by 1 , or else see if inserting for both of them and (minimum operations that make j+1 to i-1 segement palidrome(it is a palidrome)) dp[i-1][j+1] is lesser or not. by formula                                                          dp[i][j]=min(2+dp[i-1][j+1],1+min(dp[i][j+1],dp[i-1][j]))   <-like not match condition in dp on strings
```cpp  
class Solution {
public:
    int minInsertions(string s) {
        vector<vector<int>>dp(s.size()+1,vector<int>(s.size()+1,0));
        // j<>i
        for(int i=1;i<=s.size();i++){
            for(int j=i-1;j>0;j--){
                // if(i<=j){
                if(s[i-1]==s[j-1]){
                    dp[i][j]=dp[i-1][j+1];
                }else{
                    dp[i][j]=min(2+dp[i-1][j+1],1+min(dp[i][j+1],dp[i-1][j]));
                }
                // }
            }
        }
        // for(auto i:dp){
        //     for(auto j:i){
        //         cout<<j<<' ';
        //     }
        //     cout<<endl;
        // }
        return dp[s.size()][1];
    }
};
```

