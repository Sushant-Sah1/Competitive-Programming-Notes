# Topological Sort

[Home](../../../README.md)

## What is it
An order of the nodes of a directed graph, where for every edge u→v, **u comes before v**. u can be anywhere before v, not only just before it.

It exists only if there is no cycle (DAG). In a cycle everyone has to come before everyone else, which is impossible. There can be many correct orders.

![all the arrows go to the right](../../../images/topo.png)

## With bfs (Kahn's algorithm)
Indegree = number of edges which come into a node = how many things it still waits for.
1. put all the nodes with indegree 0 in the queue
2. take one out and put it in the answer
3. remove its edges: indegree of each neighbour decreases by 1. If it becomes 0, push it

```cpp
vector<ll> topo(vector<vector<ll>>&adj,ll n){
    vector<ll>indegree(n+1,0);
    for(int i=1;i<=n;i++){
        for(auto j:adj[i]){
            indegree[j]++;
        }
    }
    queue<ll>q;
    for(int i=1;i<=n;i++){
        if(indegree[i]==0){
            q.push(i);
        }
    }
    vector<ll>ans;
    while(!q.empty()){
        ll x=q.front();
        q.pop();
        ans.push_back(x);
        for(auto i:adj[x]){
            indegree[i]--;
            if(indegree[i]==0){
                q.push(i);
            }
        }
    }
    return ans;      // size less than n means there is a cycle
}
```
**Use case:** 1→2, 1→3, 2→4, 3→4, 4→5

| taken | indegree after it (1 to 5) | queue |
|---|---|---|
| start | 0 1 1 2 1 | 1 |
| 1 | 0 0 0 2 1 | 2 3 |
| 2 | 0 0 0 1 1 | 3 |
| 3 | 0 0 0 0 1 | 4 |
| 4 | 0 0 0 0 0 | 5 |
| 5 | | empty |

**Cycle check:** the nodes of a cycle wait for each other, so their indegree never becomes 0. Then the answer has less than n nodes.

## With dfs
Push a node in a stack **after** all its neighbours are finished. So everything which must come after it is already below it. Then the stack from top to bottom is the order.
```cpp
void topoDfs(vector<vector<ll>>&adj,vector<bool>&vis,stack<ll>&st,ll cur){
    vis[cur]=true;
    for(auto i:adj[cur]){
        if(!vis[i]){
            topoDfs(adj,vis,st,i);
        }
    }
    st.push(cur);
}
// call it for each i from 1 to n which is not visited
```
On the same graph it gives 1 3 2 4 5, also correct. This one can't tell if there is a cycle.

Both are O(n+m).

## Shortest path in a DAG
Go through the nodes in the topological order. When we come to a node, everything which can reach it is already done, so its distance is final. Then use it to make its neighbours better.
```cpp
vector<ll> dagShortest(vector<vector<vector<ll>>>&adj,vector<ll>&order,ll src,ll n){   // adj[u] has {v,weight}
    vector<ll>dist(n+1,1e18);
    dist[src]=0;
    for(auto i:order){
        if(dist[i]!=1e18){           // i can be reached
            for(auto j:adj[i]){
                dist[j[0]]=min(dist[j[0]],dist[i]+j[1]);
            }
        }
    }
    return dist;
}
```
**Use case:** 1→2 (2), 1→3 (5), 2→3 (1), 2→4 (7), 3→4 (3), order 1 2 3 4.

![distances in topological order](../../../images/dag-shortest.png)

TC = O(n+m), better than [Dijkstra](../Dijkstra/Theory.md), and negative weights are also fine.

## What to look for
- some things must be done before others, like courses or tasks
- [dp on a directed graph](../DP-on-Graphs/Theory.md): this is the order in which the dp is filled
