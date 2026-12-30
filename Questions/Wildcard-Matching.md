# Wildcard Matching
[LeetCode 44](https://leetcode.com/problems/wildcard-matching/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** `*` matching many characters is the same as deleting a character of s and staying on the `*`.

<!-- used:start -->
**Used in**
- [DP / Matching Two Strings](../Topics/DP/Matching/Questions.md#one-symbol-which-matches-many): One symbol which matches many
<!-- used:end -->

## Statement
Pattern p has letters, `?` (matches any one character) and `*` (matches any sequence, also empty). Check if p matches the whole string s.

## Full logic
1. dp[i][j] = do the first i characters of s match with the first j characters of p.
2. Letter: must be equal, then dp[i-1][j-1]. Otherwise false.
3. `?`: always one character, dp[i-1][j-1].
4. `*`: or of these three
    - matches nothing: dp[i][j-1]
    - matches only this character: dp[i-1][j-1]
    - matches this one and more before it: dp[i-1][j], as the `*` is still there
5. Base: dp[0][0] is true. An empty s matches only if the pattern is all `*` till there, so dp[0][j] is true till the first one which isn't `*`.

![working](../images/wildcard-1.jpg)

**Example:** s=adceb, p=*a*b. First `*` is empty, a matches a, second `*` takes dce, b matches b. True.

[Lecture](https://www.youtube.com/watch?v=ZmlQ3vgAOMo)

<details><summary><b>Code</b></summary>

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
</details>
