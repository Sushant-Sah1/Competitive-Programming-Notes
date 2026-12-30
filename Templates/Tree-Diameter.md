# Tree Diameter

- diameter is the maximum distance between any 2 nodes
- the longest path has one highest node. At each node, take it as the highest point and add the 2 longest paths going down to its children
- to the parent return only 1 path, the longest

```cpp
ll treediameter(vector<vector<ll>>&adj,ll cur,ll par,ll&ans){
    ll m1=0,m2=0;   // careful with the initialization
    ll c=0;
    for(auto i:adj[cur]){
        if(i!=par){
            ll x=treediameter(adj,i,cur,ans);
            c=max(c,x);
            if(x>=m1){
                m2=m1;
                m1=x;
            }else if(x>m2){
                m2=x;
            }
        }
    }
    ans=max(ans,m1+m2);
    return (c+1);
}
```

Call it with `ans=0`: `treediameter(adj,1,-1,ans);`
