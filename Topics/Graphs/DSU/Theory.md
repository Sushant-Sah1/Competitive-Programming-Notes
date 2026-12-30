# DSU (Disjoint Set)

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
It keeps groups, and does two things almost in O(1):
- **are u and v in the same group?**
- **join the groups of u and v**

A dfs can also answer the first one, but it takes O(n+m) each time. When the graph keeps changing, DSU is the one to use.

## How it works
- Each group is a small tree, and its top is the leader (ultimate parent). At first everyone is their own leader.
- **find:** go up till the leader. On the way back, connect every node directly to the leader, so next time it is one step (path compression).
- **union:** put the leader of the smaller group under the leader of the bigger one, so the tree doesn't become long.
- `size` (also called rank) is the number of nodes in the group, 1 for everyone at first. Only the leader's size is correct, so add it only there.

**Why the smaller one goes under:** each node of the group which goes under becomes one step farther from its leader. So let it happen to fewer nodes, and find has fewer steps to do.

![the path before and after find](../../../images/dsu-compress.png)

![groups after each union](../../../images/dsu.png)

## Template
```cpp
class DisjointSet{
    vector<int>parent; 
    vector<int>size; 
public:
    DisjointSet(int n){
        size.resize(n+1,1);
        parent.resize(n+1);
        for(int i=1;i<=n;i++){
            parent[i]=i;
        }
    }
    int findUPar(int node){
        if(node==parent[node]){
            return node;
        }
        return parent[node]=findUPar(parent[node]);
    }
    void unionBySize(int u,int v){
        int ulp_u=findUPar(u);
        int ulp_v=findUPar(v);
        if(ulp_u==ulp_v){
            return;
        }else if(size[ulp_u]<size[ulp_v]){
            parent[ulp_u]=ulp_v;
            size[ulp_v]+=size[ulp_u];
        }else{
            parent[ulp_v]=ulp_u;
            size[ulp_u]+=size[ulp_v];
        }
    }
};
```
**Use case:** `DisjointSet ds(5);`

| call | groups after it |
|---|---|
| `ds.unionBySize(1,2)` | {1,2} {3} {4} {5} |
| `ds.unionBySize(3,4)` | {1,2} {3,4} {5} |
| `ds.unionBySize(2,3)` | {1,2,3,4} {5} |
| `ds.findUPar(1)==ds.findUPar(4)` | true |
| `ds.findUPar(1)==ds.findUPar(5)` | false |

## What to look for
- the question is about being connected
- "if a and b, and b and c, then also a and c"
- one choice forces another one: join them, and each group is decided together

## Keep in mind
- compare `findUPar(u)`, not `parent[u]`
- number of groups = number of different leaders

## Ideas and their questions
<!-- ideas:start -->
- [One choice decides the full group](Questions.md#one-choice-decides-the-full-group): The Infero Selection Mystery
- [Skip the edges which connect nothing new](Questions.md#skip-the-edges-which-connect-nothing-new): Spellbinding Strings
<!-- ideas:end -->
