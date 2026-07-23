# [Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/description/)  


>Given an n x n array of integers matrix, return the minimum sum of any falling path through matrix.

A falling path starts at any element in the first row and chooses the element in the next row that is either directly below or diagonally left/right. Specifically, the next element from position (row, col) will be (row + 1, col - 1), (row + 1, col), or (row + 1, col + 1).

     
```cpp  
class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        // doing bottom top dp;
        // doesnt matter which direction we choose as both sides are smae.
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