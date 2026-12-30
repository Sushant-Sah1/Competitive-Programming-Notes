# DP on Graphs and Trees

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The same as dp on an array. Only the previous states are not i-1, they come from the edges.
- **tree:** a node waits for all its **children**. So a dfs does it, see [Tree DFS](../../Trees/DFS/Theory.md)
- **directed graph without cycles (DAG):** a node waits for all the nodes which **point to it**. So an order is needed where they come first

If all the edges go from a smaller number to a bigger one, the order is just 1 to n.

## How to write it
```cpp
for(int i=1;i<=n;i++){
    if(dp[i]!=-1){              // i can be reached
        for(auto j:adj[i]){
            // use dp[i] to make dp[j] better
        }
    }
}
```
**Use case:** longest path from 1, edges 1→2, 1→3, 2→3, 3→4. dp[1]=0. From 1: dp[2]=1, dp[3]=1. From 2: dp[3]=2. From 3: dp[4]=3.

![dp on the example](../../../images/dag.png)

## Keep in mind
- trying all the paths with a dfs is exponential. dp keeps only the best value of each node.
- with cycles there is no order, so dp doesn't work directly

## Ideas and their questions
<!-- ideas:start -->
- [Best value at each node](Questions.md#best-value-at-each-node): Fewer Batteries
- [Join the children](Questions.md#join-the-children): Cherry Tree, Tree Colorings
<!-- ideas:end -->
