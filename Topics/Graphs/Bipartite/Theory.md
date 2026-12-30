# Bipartite Graph

[Home](../../../README.md)

## What is it
The nodes can be coloured with 2 colours such that **no edge joins the same colour**. So the nodes split into 2 groups, and every edge goes from one group to the other.

**Bipartite = there is no cycle of odd length.**
- going along a cycle the colour changes at each step. After an odd number of steps we come back with the wrong colour
- a graph without cycles (like a tree) is always bipartite

![even cycle works, odd cycle doesn't](../../../images/bipartite.png)

## Template
Give the start colour 0, and each neighbour the opposite colour. If a neighbour already has a colour, it must be the opposite one.
```cpp
bool bipartite(vector<vector<ll>>&adj,vector<ll>&col,ll cur){   // col is -1 at first
    for(auto i:adj[cur]){
        if(col[i]==-1){
            col[i]=1-col[cur];
            if(!bipartite(adj,col,i)){
                return false;
            }
        }else if(col[i]==col[cur]){
            return false;
        }
    }
    return true;
}
// for each i with col[i]==-1: col[i]=0, then bipartite(adj,col,i)
```
TC = O(n+m).

With bfs:
```cpp
bool bipartiteBfs(vector<vector<ll>>&adj,vector<ll>&col,ll src){   // col is -1 at first
    queue<ll>q;
    col[src]=0;
    q.push(src);
    while(!q.empty()){
        ll x=q.front();
        q.pop();
        for(auto i:adj[x]){
            if(col[i]==-1){
                col[i]=1-col[x];
                q.push(i);
            }else if(col[i]==col[x]){
                return false;
            }
        }
    }
    return true;
}
```

**Use case:** 1-2, 2-3, 3-1. col[1]=0, col[2]=1, col[3]=0. Now 3 and 1 are joined and both are 0, so not bipartite.

## Keep in mind
- check every component. If one is not bipartite, the graph is not
- the parent is not needed, it always has the opposite colour

## What to look for
- divide into 2 groups such that the ones who don't go together are in different groups
- something changes between 2 states at each step, like odd and even
