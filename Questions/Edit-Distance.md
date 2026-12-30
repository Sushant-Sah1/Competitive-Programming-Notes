# Edit Distance
[LeetCode 72](https://leetcode.com/problems/edit-distance/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** no match gives 3 choices, and each of them is one neighbour: delete (up), insert (left), replace (diagonal).

<!-- used:start -->
**Used in**
- [DP / Matching Two Strings](../Topics/DP/Matching/Questions.md#insert-delete-replace): Insert, delete, replace
<!-- used:end -->

## Statement
Insert, delete or replace one character in one step. Find the least steps to convert word1 to word2.

## Full logic
1. dp[i][j] = least steps to make the first i characters of word1 equal to the first j of word2.
2. **Match:** nothing to do, dp[i-1][j-1].
3. **No match:** 1 + min of
    - delete word1[i]: dp[i-1][j]
    - insert word2[j] after word1[i]: dp[i][j-1]
    - replace word1[i] with word2[j]: dp[i-1][j-1]
4. Base: dp[i][0]=i delete all, dp[0][j]=j insert all.

**Example:** horse to ros. Replace h with r, delete r, delete e. Answer 3.

## What went wrong
In the old note the min had dp[i][j-1] written two times and dp[i-1][j] was missing, so deleting was never tried. Write all 3 neighbours and check them once.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int minDistance(string word1, string word2) {
        vector<vector<int>>dp(word1.size()+1,vector<int>(word2.size()+1,0));
        for(int i=0;i<=word1.size();i++){
            dp[i][0]=i;
        }
        for(int i=0;i<=word2.size();i++){
            dp[0][i]=i;
        }
        for(int i=1;i<=word1.size();i++){
            for(int j=1;j<=word2.size();j++){
                if(word1[i-1]==word2[j-1]){
                    dp[i][j]=dp[i-1][j-1];
                }else{
                    dp[i][j]=1+min(dp[i-1][j-1],min(dp[i-1][j],dp[i][j-1]));
                }
            }
        }
        return dp[word1.size()][word2.size()];
    }
};
```
</details>
