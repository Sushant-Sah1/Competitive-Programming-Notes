# Tree DFS

- `par` is used so we don't go back to the node we came from
- leaf: `adj[cur].size()==1 && par!=-1`

```cpp
void dfs(vector<vector<ll>>&adj,ll cur,ll par){

    // after entering this , we check if the states are fine or not

    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,i,cur);
        }
    }

    // compute after traversing through children and getting required info

}
```
