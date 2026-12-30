# Unique Paths
[LeetCode 62](https://leetcode.com/problems/unique-paths/description/) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** the last step into a cell is from above or from the left. So the ways of both are added.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#from-the-cells-already-solved): From the cells already solved
<!-- used:end -->

## Statement
An m x n grid. Count the paths from the top left to the bottom right, moving only right or down.

m, n<=100

## Full logic
1. dp[i][j] = number of ways to reach (i,j).
2. The last move is either down from (i-1,j) or right from (i,j-1). These are different paths, so dp[i][j]=dp[i-1][j]+dp[i][j-1].
3. The first row and the first column have only 1 way.
4. Only the row above is needed, so keep one row `v`. v[j] is the cell above, and temp[j-1] is the cell on the left.

**Example:** 3x3

| | | |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 2 | 3 |
| 1 | 3 | 6 |

6 ways.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int uniquePaths(int m, int n) {
        vector<int>v(n,0);
        vector<int>temp(n,0);
        v[0]=1;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(j==0){
                    temp[j]=(v[j]);
                }else{
                    temp[j]=(temp[j-1]+v[j]);
                }
            }
            v=temp;
        }
        return v.back();
    }
};
```
</details>
