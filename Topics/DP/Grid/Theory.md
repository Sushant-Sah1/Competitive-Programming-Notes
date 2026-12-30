# DP on Grids

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Move in a grid and find the best path or count the paths. dp[i][j] = answer to reach (i,j).

## Which directions are allowed
- **only right and down:** we never come back to a cell. So dp works, a cell needs only above and left.
- **all 4 directions:** we can come back to the same cell. Then it needs a visited array like graphs, a normal dp doesn't work.

![from above and from the left](../../../images/grid-from.png)

It can also be done from the end to the start, sometimes that is easier.

## Template
Minimum sum with only one row stored:
```cpp
vector<int>v(m,0),temp(m,0);
for(int i=0;i<n;i++){
    for(int j=0;j<m;j++){
        if(i==0 && j==0){
            temp[j]=grid[i][j];
        }else if(j==0){
            temp[j]=v[j]+grid[i][j];         // only from above
        }else if(i==0){
            temp[j]=temp[j-1]+grid[i][j];    // only from the left
        }else{
            temp[j]=grid[i][j]+min(v[j],temp[j-1]);
        }
    }
    v=temp;   // after the full row
}
```
v = row above, temp = current row.

**Use case:** 1 3 / 2 1

| | j=0 | j=1 |
|---|---|---|
| i=0 | 1 | 4 |
| i=1 | 3 | 1+min(4,3) = 4 |

Answer 4 (1, 2, 1).

## Two types
**Static:** the grid is fixed. Each cell comes directly from the cells already solved. Min, max, count, all are the same code.

**Dynamic:** the grid changes with a choice (even a single cell). Then the old answers were for another grid and can't be used directly. Find these before:
- forward[i][j] = best from the start to (i,j)
- backward[i][j] = best from (i,j) to the end
- best path through (i,j) = forward+backward-a[i][j]

## Keep in mind
- first row and first column have only one way in
- start or end anywhere: base is the whole first row, answer is over the whole last row
- two things moving together must be in the same state

## Ideas and their questions
<!-- ideas:start -->
- [From the cells already solved](Questions.md#from-the-cells-already-solved): Minimum Path Sum, Unique Paths, Unique Paths II, Triangle, Minimum Falling Path Sum
- [Two moving together](Questions.md#two-moving-together): Cherry Pickup II
- [The grid changes with a choice](Questions.md#the-grid-changes-with-a-choice): The Turtle Strikes Back
<!-- ideas:end -->
