# Tree DFS

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is a tree
n nodes, all connected, with no cycle.
- it always has n-1 edges
- there is only 1 path between any 2 nodes, so it is also the shortest
- the distance between 2 nodes doesn't depend on the root
- all the ways of walking from u to v have the same parity of steps

Tree questions are mostly: dfs, bfs, construction, an observation, or interactive.

## Taking the input
```cpp
vector<vector<ll>>adj(n+1);
for(int i=0;i<n-1;i++){
    ll u;cin>>u;
    ll v;cin>>v;
    adj[u].push_back(v);
    adj[v].push_back(u);
}
```

## Template
Go to a child, finish everything below it, and come back. `par` is there so that we don't go back to where we came from.
```cpp
void dfs(vector<vector<ll>>&adj,ll cur,ll par){

    // after entering this, we check if the states are fine or not

    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,i,cur);
        }
    }

    // compute after going through the children and getting the required info

}
```
Call: `dfs(adj,1,-1);`

## Return something from the children
Most questions are solved by one question: **what does the parent need to know from this child?** Return only that.

**Use case:** size of each subtree.
```cpp
ll dfs(vector<vector<ll>>&adj,vector<ll>&sz,ll cur,ll par){
    ll s=1;                       // the node itself
    for(auto i:adj[cur]){
        if(i!=par){
            s+=dfs(adj,sz,i,cur);
        }
    }
    sz[cur]=s;
    return s;
}
```
For the tree 1-2, 1-3, 3-4, 3-5 with root 1:

![subtree sizes](../../../images/tree-sizes.png)

| node | from children | size |
|---|---|---|
| 2, 4, 5 | | 1 |
| 3 | 1+1 | 3 |
| 1 | 1+3 | 5 |

## Keep in mind
- **leaf:** `adj[cur].size()==1 && par!=-1`. The root can also have only 1 neighbour, and it isn't a leaf
- the last step (adding the edge to the parent) must not be done for the root
- in LeetCode questions the children are given directly, so no par is needed

## Ideas and their questions
<!-- ideas:start -->
- [Return only what the parent needs](Questions.md#return-only-what-the-parent-needs): Cherry Tree, Maximum Gain Walk, Gas Station, To Be Discontinued, Wildflower
- [Children multiply](Questions.md#children-multiply): Tree Colorings
<!-- ideas:end -->
