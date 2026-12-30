# Strongly Connected Components (Kosaraju)

[Home](../../../README.md)

## What is it
Only for **directed** graphs. A strongly connected component (SCC) is a biggest group where everyone can reach everyone: for any u and v in it, there is a path from u to v and also from v to u.

A node alone can also be one SCC.

![three groups](../../../images/scc.png)

## How to think
Look at the groups: SCC1 → SCC2 → SCC3. Between two groups the edges go only in one direction, otherwise they would be the same group.

- If a dfs starts in SCC1, it goes to all the groups and mixes them.
- **Reverse all the edges.** Inside a group nothing changes, everyone can still reach everyone. But now SCC1 ← SCC2 ← SCC3. So a dfs from SCC1 can't leave it, and it gives exactly one group.
- After SCC1 is done, start from SCC2. It can only go to SCC1, which is already visited. So again exactly one group.

![after reversing, a dfs can't leave the group](../../../images/scc-reverse.png)

**So how do we know which group is first?** By the finishing time. The node which finishes **last** in a dfs is always in a first group. So push each node in a stack after its neighbours are finished, just like in [topological sort](../Topological-Sort/Theory.md).

## Template
1. dfs on the graph, push each node when it finishes
2. reverse all the edges
3. take nodes from the stack. If it isn't visited, one dfs from it on the reversed graph is one SCC

```cpp
void finish(vector<vector<ll>>&adj,vector<bool>&vis,stack<ll>&st,ll cur){
    vis[cur]=true;
    for(auto i:adj[cur]){
        if(!vis[i]){
            finish(adj,vis,st,i);
        }
    }
    st.push(cur);
}

void collect(vector<vector<ll>>&radj,vector<bool>&vis,vector<ll>&store,ll cur){
    vis[cur]=true;
    store.push_back(cur);
    for(auto i:radj[cur]){
        if(!vis[i]){
            collect(radj,vis,store,i);
        }
    }
}

vector<vector<ll>> kosaraju(vector<vector<ll>>&adj,ll n){
    vector<bool>vis(n+1,false);
    stack<ll>st;
    for(int i=1;i<=n;i++){
        if(!vis[i]){
            finish(adj,vis,st,i);
        }
    }
    vector<vector<ll>>radj(n+1);
    for(int i=1;i<=n;i++){
        vis[i]=false;
        for(auto j:adj[i]){
            radj[j].push_back(i);
        }
    }
    vector<vector<ll>>sccs;
    while(!st.empty()){
        ll x=st.top();
        st.pop();
        if(!vis[x]){
            vector<ll>store;
            collect(radj,vis,store,x);
            sccs.push_back(store);
        }
    }
    return sccs;     // sccs.size() is the number of SCCs
}
```
TC = O(n+m).

**Use case:** 1→2, 2→3, 3→1, 3→4, 4→5, 5→4, 5→6. Finishing order is 6 5 4 3 2 1, so the stack starts with 1.

| start | dfs on the reversed graph | SCC |
|---|---|---|
| 1 | 1, 3, 2 | {1,2,3} |
| 2, 3 | already visited | |
| 4 | 4, 5 (3 is visited) | {4,5} |
| 5 | already visited | |
| 6 | 6 (5 is visited) | {6} |

## Keep in mind
- `vis` has to be cleared before the second dfs
- we sort the **nodes** by finishing time, not the edges

## What to look for
- directed graph, and "can go and also come back"
- join each SCC into one node: the graph which is left has no cycle, so topological sort and dp work on it
