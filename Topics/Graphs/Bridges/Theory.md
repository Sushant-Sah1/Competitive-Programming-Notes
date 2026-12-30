# Bridges (Tarjan)

[Home](../../../README.md)

## What is it
A bridge is an edge which breaks its component into 2 parts when it is removed. It is for undirected graphs.

Removing each edge and doing a dfs is O(m*(n+m)). Tarjan's algorithm finds all of them in one dfs.

## How to think
In the dfs give each node two values:
- **tin:** the time when we entered it (1, 2, 3...)
- **low:** the smallest time which it or anything below it can reach, **without using the edge to its parent**

An edge cur-child is a bridge if the child's side has no other way to go up to cur or above it:

**low[child] > tin[cur]**

![tin and low of each node](../../../images/bridges.png)

3-4 is a bridge: from 4, 5 and 6 the smallest time we can reach is 4, but 3 was entered at time 3. So without this edge they can't come back.

## Template
```cpp
void bridges(vector<vector<ll>>&adj,vector<ll>&tin,vector<ll>&low,vector<vector<ll>>&ans,ll&t,ll cur,ll par){   // tin is 0 at first
    t++;
    tin[cur]=t;
    low[cur]=t;
    for(auto i:adj[cur]){
        if(i!=par){
            if(tin[i]==0){                       // not visited
                bridges(adj,tin,low,ans,t,i,cur);
                low[cur]=min(low[cur],low[i]);
                if(low[i]>tin[cur]){
                    ans.push_back({cur,i});
                }
            }else{                               // visited, another way up
                low[cur]=min(low[cur],tin[i]);
            }
        }
    }
}
// ll t=0; for each i with tin[i]==0: bridges(adj,tin,low,ans,t,i,-1)
```
TC = O(n+m).

**Use case:** 1-2, 2-3, 3-1, 3-4, 4-5, 5-6, 6-4

| node | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| tin | 1 | 2 | 3 | 4 | 5 | 6 |
| low | 1 | 1 | 1 | 4 | 4 | 4 |

- 3 sees 1 (visited), so low[3]=1. It goes up to 2 also. low[3]>tin[2] is 1>2, no
- 6 sees 4, so low[6]=4 and low[5]=4
- low[4]>tin[3] is 4>3, yes. So 3-4 is the only bridge

## Keep in mind
- update low from the child **after** coming back from its dfs
- for a visited neighbour, low[i] in place of tin[i] also works for bridges. But for [articulation points](../Articulation-Points/Theory.md) only tin[i] is right, so always use tin[i] and there is only one thing to remember
- if two edges can join the same 2 nodes, don't skip by the parent node, skip by the edge's index. None of those two is a bridge

## What to look for
- an edge which **must** be used, or a critical connection
- an edge is not a bridge = it is on some cycle
