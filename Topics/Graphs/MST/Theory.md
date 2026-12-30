# Minimum Spanning Tree

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
**Spanning tree:** keep n-1 edges of the graph such that all the nodes are still connected. **Minimum** spanning tree: the one with the least total weight. There can be many.

## Kruskal
Sort the edges by weight. Take each one if it connects two different groups, and skip it if it makes a cycle. It uses [DSU](../DSU/Theory.md).
```cpp
ll kruskal(ll n,vector<vector<ll>>&edges){   // {weight,u,v}
    sort(edges.begin(),edges.end());
    DisjointSet ds(n);
    ll sum=0;
    for(auto i:edges){
        if(ds.findUPar(i[1])!=ds.findUPar(i[2])){
            sum+=i[0];
            ds.unionBySize(i[1],i[2]);
        }
    }
    return sum;
}
```
To get the edges also, store `i` in an answer vector where the sum is increased. A priority queue with the smallest edge on top also works in place of sorting.

**Why it works:** the cheapest edge between two groups is always safe to take. If some tree doesn't use it, add it, and remove a costlier one from the cycle that it makes.

**Use case:** edges (weight,u,v): (1,1,2) (2,2,3) (3,1,3) (4,3,4).

![edges taken by Kruskal](../../../images/mst.png)

| edge | groups before | taken? |
|---|---|---|
| 1: 1-2 | {1} {2} {3} {4} | yes |
| 2: 2-3 | {1,2} {3} {4} | yes |
| 3: 1-3 | {1,2,3} {4} | no, cycle |
| 4: 3-4 | {1,2,3} {4} | yes |

Sum = 1+2+4 = 7.

## Prim
Start from one node, and always take the cheapest edge which goes to a new node.
```cpp
ll prim(ll n,vector<vector<vector<ll>>>&adj){   // adj[u] has {v,weight}
    vector<bool>vis(n+1,false);
    priority_queue<vector<ll>,vector<vector<ll>>,greater<vector<ll>>>pq;   // {weight,node}
    pq.push({0,1});
    ll sum=0;
    while(!pq.empty()){
        vector<ll>x=pq.top();
        pq.pop();
        if(!vis[x[1]]){
            vis[x[1]]=true;
            sum+=x[0];
            for(auto i:adj[x[1]]){
                if(!vis[i[0]]){
                    pq.push({i[1],i[0]});
                }
            }
        }
    }
    return sum;
}
```
To get the edges also, keep the parent in the queue. Only these lines change:
```cpp
pq.push({0,1,-1});                      // {weight,node,parent}

if(x[2]!=-1){                           // after the vis check
    ans.push_back({x[2],x[1]});         // this edge is in the tree
}

pq.push({i[1],i[0],x[1]});
```

**Why `vis` is checked when taking out:** a node can be in the queue many times with different weights. The first time it comes out is the cheapest one, the others are skipped.

Both are O(m log m).

## What to look for
- connect everything with the least cost
- things which are already connected through others are not needed again, so no cycles

## Ideas and their questions
<!-- ideas:start -->
- [Remove the useless connections](Questions.md#remove-the-useless-connections): Spellbinding Strings
<!-- ideas:end -->
