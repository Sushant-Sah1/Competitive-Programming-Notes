# Unique Paths II
[LeetCode 63](https://leetcode.com/problems/unique-paths-ii/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** counting, so add the ways from above and from the left. An obstacle has 0 ways.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#from-the-cells-already-solved): From the cells already solved
<!-- used:end -->

## Statement
Count the paths from the top left to the bottom right, moving only right or down, without going through the cells with 1.

## Full logic
1. dp[i][j] = number of ways to reach (i,j) = dp[i-1][j]+dp[i][j-1].
2. If it is an obstacle, dp is 0, nobody can pass from it.
3. Start is 1 (if it isn't an obstacle).
4. In the one row version, v[0]=1 before starting. temp[j] adds the new left one and the old same place.

**Example:** 3x3 with the obstacle in the middle. 2 ways, one around each side.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& obstacleGrid) {
        int m=obstacleGrid.size(),n=obstacleGrid[0].size();
        vector<int>v(n,0),temp(n,0);
        v[0]=1;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(obstacleGrid[i][j]==1){
                    temp[j]=0;
                }else if(j==0){
                    temp[j]=v[j];
                }else{
                    temp[j]=temp[j-1]+v[j];
                }
            }
            v=temp;
        }
        return v.back();
    }
};
```
</details>
