# Minimum Falling Path Sum
[LeetCode 931](https://leetcode.com/problems/minimum-falling-path-sum/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** 3 cells above in place of 2, and it can start and end anywhere.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#from-the-cells-already-solved): From the cells already solved
<!-- used:end -->

## Statement
Start from any cell of the first row. In each step go down to the same column, or one left or one right. Find the least sum to reach the last row.

## Full logic
1. dp[i][j] = least sum to reach (i,j) = matrix[i][j] + min of the 3 cells above (j-1, j, j+1).
2. First and last column have only 2 of them.
3. Start anywhere: the first row is the base as it is. End anywhere: min of the last row.
4. Top to bottom or bottom to top gives the same, both sides are similar.

**Example:** 2 1 3 / 6 5 4 / 7 8 9. Path 1 5 7 = 13.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        for(int i=1;i<matrix.size();i++){
            for(int j=0;j<matrix[0].size();j++){
                if(j==0){
                    matrix[i][j]+=min(matrix[i-1][j],matrix[i-1][j+1]);
                }else if(j==matrix[0].size()-1){
                    matrix[i][j]+=min(matrix[i-1][j],matrix[i-1][j-1]);
                }else{ 
                    matrix[i][j]+=min(matrix[i-1][j],min(matrix[i-1][j-1],matrix[i-1][j+1]));
                }
            }
        }
        int ans=INT_MAX;
        for(auto j:matrix[matrix.size()-1]){
            ans=min(ans,j);
        }
        return ans;
    }
};
```
</details>
