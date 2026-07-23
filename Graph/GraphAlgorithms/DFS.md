# DFS

>note if not connected graph , trverse through each node and if not visited , traverse it
```cpp
    // ... previous code...
    vector<bool>vis(n+1);
    for(int i=1;i<=n;i++){
        if(!vis[i]){
            traversalAlgorithm(i);
        }
    }
    // ... next code...
```


## General DFS Algorithm
```cpp
void dfs(vector<vector<ll>>&adj,vector<bool>&vis,ll cur,ll par){

    // after entering this , we check if the states are fine or not

    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,vis,i,cur);
        }
    }

    // compute after travseing though children and getting required info

}
```


### DFS traversal
```cpp
void dfs(vector<vector<ll>>&adj,vector<bool>&vis,ll cur,ll par){
    if(vis[cur]){
        return;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,vis,i,cur);
        }
    }
}
```