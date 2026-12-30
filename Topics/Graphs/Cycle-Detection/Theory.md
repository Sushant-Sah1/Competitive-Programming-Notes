# Cycle Detection

[Home](../../../README.md)

## What is it
A cycle: start from a node, follow edges without using the same edge again, and come back to it. The way to find it is **different for undirected and directed graphs**.

## Undirected graph
Go with dfs (or bfs) and remember the parent. If a neighbour is **visited and is not the parent**, we reached it from two different ways. So there is a cycle.

![4 sees 2 again](../../../images/cycle-undirected.png)

```cpp
bool cycleUndirected(vector<vector<ll>>&adj,vector<bool>&vis,ll cur,ll par){
    vis[cur]=true;
    for(auto i:adj[cur]){
        if(i!=par){
            if(!vis[i]){
                if(cycleUndirected(adj,vis,i,cur)){
                    return true;
                }
            }else{
                return true;
            }
        }
    }
    return false;
}
```
**Use case:** edges 1-2, 2-3, 3-4, 4-2. dfs goes 1, 2, 3, 4. From 4 it sees 2: visited, and its parent is 3. So yes.

With bfs it is the same, keep {node,parent} in the queue.
```cpp
bool cycleBfs(vector<vector<ll>>&adj,vector<bool>&vis,ll src){
    queue<vector<ll>>q;            // {node,parent}
    vis[src]=true;
    q.push({src,-1});
    while(!q.empty()){
        vector<ll>x=q.front();
        q.pop();
        for(auto i:adj[x[0]]){
            if(!vis[i]){
                vis[i]=true;
                q.push({i,x[0]});
            }else if(i!=x[1]){
                return true;
            }
        }
    }
    return false;
}
```

## Directed graph
Here visited is not enough. A visited node can be from an older path which is already finished, and then it is not a cycle. It is a cycle only if the node is **on the path we are on now**.

So keep two arrays:
- `vis`: visited any time
- `path`: on the current path. Turn it off when coming back from the node.

![visited is not the same as on the path](../../../images/cycle-directed.png)

```cpp
bool cycleDirected(vector<vector<ll>>&adj,vector<bool>&vis,vector<bool>&path,ll cur){
    vis[cur]=true;
    path[cur]=true;
    for(auto i:adj[cur]){
        if(!vis[i]){
            if(cycleDirected(adj,vis,path,i)){
                return true;
            }
        }else if(path[i]){
            return true;
        }
    }
    path[cur]=false;       // going back, so not on the path anymore
    return false;
}
```

| neighbour is | what to do |
|---|---|
| not visited | go to it |
| visited and on the path | cycle |
| visited but not on the path | nothing, it is already checked |

**Another way:** [topological sort](../Topological-Sort/Theory.md) with bfs. If fewer than n nodes come out, there is a cycle.

TC = O(n+m) for all of them.

## Keep in mind
- start from every node which is not visited, the graph can have many components
- don't use the parent in a directed graph. 1→2 and 2→1 is a real cycle there.
- in an undirected graph, if two edges can join the same 2 nodes, the parent check misses that cycle
