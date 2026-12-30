# Longest String Chain
[LeetCode 1048](https://leetcode.com/problems/longest-string-chain/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** LIS on words. "Smaller" now means: this word is the other one with one letter removed.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#the-same-lis-with-another-condition): The same LIS with another condition
<!-- used:end -->

## Statement
Word A comes before word B if we can insert exactly one letter in A to get B. Find the longest chain of words.

## Full logic
1. Order of the list doesn't matter, so sort the words by length. The previous word is always on the left.
2. val[i] = longest chain ending at word i. For each j<i whose length is exactly one less, and which can become word i: `val[i]=1+max(val[j])`.
3. **How to check if s2 becomes s1 with one more letter:** two pointers.
    - same letters: move both
    - different: move only in the bigger one and count it (t++)
    - it is ok if t is 0 or 1. It is 0 when the extra letter is the last one.

**Example:** a, b, ba, bca, bda, bdca. Chain: a, ba, bda, bdca. Answer 4.

Other checks which also work but are slower: LCS of both equals the smaller length, or remove each letter once and compare.

<details><summary><b>Code</b></summary>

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
        return ans;
    }
};
```
</details>

<details><summary><b>Code</b> (the other two checks)</summary>

```cpp
// way 1: the smaller word is the LCS of both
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
// check: lcs(words[i],words[j])==words[j].size()

// way 2: remove each letter of the bigger word once and compare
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
```
</details>
