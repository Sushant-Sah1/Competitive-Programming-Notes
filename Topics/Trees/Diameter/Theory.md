# Tree Diameter

[Home](../../../README.md)

## What is it
The biggest distance between any 2 nodes of the tree.

## How to think
Every path has one highest node, where it stops going up and starts going down. So for each node: "if this is the highest one, what is the longest path?" It is the 2 longest ways down, through 2 different children.

But a parent can only continue **one** of them. So:
- update the answer with both
- return only the longest one

## Template
```cpp
ll treediameter(vector<vector<ll>>&adj,ll cur,ll par,ll&ans){
    ll m1=0,m2=0;   // the two longest ways down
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
    return (c+1);   // +1 for the edge to the parent
}
```
Call: `ll ans=0; treediameter(adj,1,-1,ans);`

**Use case:** 1-2, 2-3, 2-4, 4-5 with root 1.

![the longest path](../../../images/tree-diameter.png)

| node | m1, m2 | ans | returns |
|---|---|---|---|
| 3 | 0, 0 | 0 | 1 |
| 5 | 0, 0 | 0 | 1 |
| 4 | 1, 0 | 1 | 2 |
| 2 | 2, 1 | 3 | 3 |
| 1 | 3, 0 | 3 | 4 |

Diameter = 3 (the path 3-2-4-5, counted in edges). The return value of the root isn't used.

## Keep in mind
- m1 and m2 start from 0. No child means the longest way down is 0. (You got this initialisation wrong in the Infernos internship contest)
- this counts edges. The number of nodes on it is ans+1
- the diameter doesn't have to go through the root
- same idea as maximum path sum: use both sides for the answer, return only one side
