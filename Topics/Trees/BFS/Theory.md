# Tree BFS (Level by Level)

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Visit the nodes level by level: first the root, then all its children, then all their children... A queue does this, since the first one in is the first one out.

## Template
```cpp
void bfs(vector<vector<ll>>&adj,ll root){
    queue<pair<ll,ll>>q;      // node, parent
    q.push({root,-1});
    while(!q.empty()){
        auto [node,par]=q.front();
        q.pop();
        for(auto i:adj[node]){
            if(i!=par){
                q.push({i,node});
            }
        }
    }
}
```

## With levels
`v[l]` has all the nodes of level l. The root is level 0.
```cpp
vector<vector<ll>> bfs(vector<vector<ll>>&adj,ll root){
    queue<vector<ll>>q;       // node, parent, level
    vector<vector<ll>>v;
    v.push_back({root});
    q.push({root,-1,0});
    while(!q.empty()){
        vector<ll>x=q.front();
        q.pop();
        ll node=x[0],par=x[1],l=x[2];
        for(auto i:adj[node]){
            if(i!=par){
                if(l+2>v.size()){
                    v.push_back({i});
                }else{
                    v[l+1].push_back(i);
                }
                q.push({i,node,l+1});
            }
        }
    }
    return v;
}
```
**Use case:** 1-2, 1-3, 3-4, 3-5 with root 1.

![the tree level by level](../../../images/tree-levels.png)

| level | v[level] |
|---|---|
| 0 | 1 |
| 1 | 2 3 |
| 2 | 4 5 |

If only the **size** of each level is needed, a dfs with the depth d is enough: `depth[d]++`.

## Ideas and their questions
<!-- ideas:start -->
- [Same level, same value](Questions.md#same-level-same-value): Maple and Tree Beauty (Easy and Hard)
<!-- ideas:end -->
