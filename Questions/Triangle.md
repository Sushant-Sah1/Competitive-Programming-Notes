# Triangle
[LeetCode 120](https://leetcode.com/problems/triangle/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** same as minimum path sum, only the two cells above are j-1 and j.

<!-- used:start -->
**Used in**
- [DP / DP on Grids](../Topics/DP/Grid/Questions.md#from-the-cells-already-solved): From the cells already solved
<!-- used:end -->

## Statement
A triangle of numbers. From index j go to j or j+1 in the next row. Find the least sum from top to bottom.

## Full logic
1. dp[i][j] = least sum to reach j in row i.
2. It is reached from j or from j-1 of the row above. The first one has only j, the last one has only j-1.
3. The code adds it into the triangle itself, no extra space.
4. It can end anywhere in the last row, so take the min of it.
5. In the recursion, stop at the last row. The old note returned -1 for "outside", but here a real sum can also be -1.

**Example:** 2 / 3 4 / 6 5 7 / 4 1 8 3. Path 2 3 5 1 = 11.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        for(int i=1;i<triangle.size();i++){
            for(int j=0;j<=i;j++){
                if(j==0){
                    triangle[i][j]+=triangle[i-1][j];
                }else if(j==i){
                    triangle[i][j]+=triangle[i-1][j-1];
                }else{
                    triangle[i][j]+=min(triangle[i-1][j],triangle[i-1][j-1]);
                }
            }
        }
        int ans=INT_MAX;
        for(auto i:triangle.back()){
            ans=min(ans,i);
        }
        return ans;
    }
};
```
</details>

<details><summary><b>Code</b> (recursion)</summary>

```cpp
int recur(vector<vector<int>>& triangle,int i,int j){
    if(i==triangle.size()-1){
        return triangle[i][j];
    }
    int l=recur(triangle,i+1,j);
    int r=recur(triangle,i+1,j+1);
    return triangle[i][j]+min(l,r);
}
// call: recur(triangle,0,0)
```
</details>
