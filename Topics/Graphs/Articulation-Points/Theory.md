# Articulation Points

[Home](../../../README.md)

## What is it
An articulation point is a **node** which breaks its component into more parts when it is removed (with all its edges). It uses the same tin and low as [bridges](../Bridges/Theory.md), so read that first.

## How to think
Remove cur. A child's side is cut off if it can't go **above** cur:

**low[child] >= tin[cur]**

Why `>=` here, and `>` for a bridge? If the child's side can come back only to cur itself (low = tin[cur]), then the edge is not needed. But cur is removed here, so coming back to cur doesn't help.

![node 3 is an articulation point but there is no bridge](../../../images/articulation.png)

**The starting node is different.** There is nothing above it, so the condition is always true for it. It is an articulation point only if it has **2 or more children in the dfs**. Children means the ones which were not visited when we went to them, not all the neighbours.

![only the dfs children count for the starting node](../../../images/articulation-root.png)

## Template
```cpp
void articulation(vector<vector<ll>>&adj,vector<ll>&tin,vector<ll>&low,vector<ll>&cnt,ll&t,ll cur,ll par){   // tin is 0 at first
    t++;
    tin[cur]=t;
    low[cur]=t;
    ll children=0;
    for(auto i:adj[cur]){
        if(i!=par){
            if(tin[i]==0){
                children++;
                articulation(adj,tin,low,cnt,t,i,cur);
                low[cur]=min(low[cur],low[i]);
                if(par!=-1 && low[i]>=tin[cur]){
                    cnt[cur]++;
                }
            }else{
                low[cur]=min(low[cur],tin[i]);   // tin and not low
            }
        }
    }
    if(par==-1){
        cnt[cur]=children-1;
    }
}
// ll t=0; for each i with tin[i]==0: articulation(adj,tin,low,cnt,t,i,-1)
// cnt[i]>0 means i is an articulation point
```
TC = O(n+m).

One node can satisfy the condition for many children. So it is counted in `cnt` and not pushed in the answer each time. If we remove i, its component breaks into cnt[i]+1 parts.

**Use case:** 1-2, 2-3, 3-1, 3-4, 4-5, 5-3. tin = 1 2 3 4 5, low = 1 1 1 3 3. For node 3 and child 4: low[4]=3 >= tin[3]=3, so 3 is an articulation point. As a bridge: 3>3 is false, so there is no bridge.

## Keep in mind
- **tin[i] for a visited neighbour, not low[i].** low[i] may go up through i itself, and i can be the node which is removed

| | Bridge | Articulation point |
|---|---|---|
| condition | low[child] > tin[cur] | low[child] >= tin[cur] |
| starting node | nothing special | 2 or more dfs children |
| visited neighbour | tin[i] (low[i] also works) | only tin[i] |
