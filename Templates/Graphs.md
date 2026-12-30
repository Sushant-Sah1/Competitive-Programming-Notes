# Graph templates

`adj` is an adjacency list, nodes are 1..n.

| Need | Use |
|---|---|
| Visit everything, components | DFS or BFS |
| Shortest path, all edges cost 1 | BFS |
| Nearest of many sources | multi-source BFS |
| Shortest path, costs >= 0 | Dijkstra |
| Shortest path, negative costs | Bellman-Ford |
| All pairs, n <= 400 | Floyd-Warshall |
| Order with "u before v" | topological sort |
| Join groups, same group? | DSU |
| Cheapest way to connect all | Kruskal |

## DFS
```cpp
// dfs
void dfs(int u, const vector<vector<int>>& adj, vector<bool>& vis) {
    vis[u] = true;
    for (int v : adj[u])
        if (!vis[v]) dfs(v, adj, vis);
}
```
**Trap:** set `vis` on entry. The old template never set it.

## BFS (one or many sources)
```cpp
// bfs
vector<int> bfs(const vector<int>& src, const vector<vector<int>>& adj) {
    vector<int> dist(adj.size(), -1);
    queue<int> q;
    for (int s : src) { dist[s] = 0; q.push(s); }
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : adj[u])                 // neighbours of the popped node
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;       // mark when pushing, not when popping
                q.push(v);
            }
    }
    return dist;                             // -1 = not reachable
}
```
**Trap:** loop over the popped node's neighbours. The old template looped over the start node's.

## Bipartite check
```cpp
// bipartite
bool bipartite(const vector<vector<int>>& adj) {
    vector<int> col(adj.size(), -1);
    for (size_t s = 1; s < adj.size(); s++) {
        if (col[s] != -1) continue;
        queue<int> q; q.push(s); col[s] = 0;
        while (!q.empty()) {
            int u = q.front(); q.pop();
            for (int v : adj[u]) {
                if (col[v] == -1) { col[v] = 1 - col[u]; q.push(v); }
                else if (col[v] == col[u]) return false;
            }
        }
    }
    return true;
}
```

## Topological sort (also finds directed cycles)
```cpp
// topo
vector<int> topo(const vector<vector<int>>& adj) {
    int n = adj.size() - 1;
    vector<int> in(n + 1), order;
    for (int u = 1; u <= n; u++) for (int v : adj[u]) in[v]++;
    queue<int> q;
    for (int u = 1; u <= n; u++) if (in[u] == 0) q.push(u);
    while (!q.empty()) {
        int u = q.front(); q.pop();
        order.push_back(u);
        for (int v : adj[u]) if (--in[v] == 0) q.push(v);
    }
    return order;                            // size < n means there is a cycle
}
```

## Dijkstra
```cpp
// dijkstra
// adj[u] = {v, cost}
vector<ll> dijkstra(int src, const vector<vector<pair<int,ll>>>& adj) {
    vector<ll> dist(adj.size(), LLONG_MAX);
    priority_queue<pair<ll,int>, vector<pair<ll,int>>, greater<>> pq;
    dist[src] = 0; pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (d > dist[u]) continue;           // old entry
        for (auto [v, w] : adj[u])
            if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
    }
    return dist;
}
```
**Trap:** wrong with negative costs. Pair order is (distance, node).

## Bellman-Ford
```cpp
// bellman
// edges = {u, v, cost}. Returns false if a negative cycle is reachable.
bool bellman(int n, int src, const vector<array<ll,3>>& edges, vector<ll>& dist) {
    dist.assign(n + 1, LLONG_MAX);
    dist[src] = 0;
    for (int i = 1; i <= n; i++) {
        bool changed = false;
        for (auto [u, v, w] : edges)
            if (dist[u] != LLONG_MAX && dist[u] + w < dist[v]) { dist[v] = dist[u] + w; changed = true; }
        if (!changed) return true;
    }
    return false;                            // still changing in round n
}
```

## Floyd-Warshall
```cpp
// floyd
// d[i][i] = 0, no edge = INF (use 1e18, so INF + INF still fits)
void floyd(vector<vector<ll>>& d) {
    int n = d.size();
    for (int k = 0; k < n; k++)              // the middle node must be the outer loop
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
}
```

## DSU
```cpp
// dsu
struct DSU {
    vector<int> par, sz;
    DSU(int n) : par(n + 1), sz(n + 1, 1) { iota(par.begin(), par.end(), 0); }
    int find(int x) { return par[x] == x ? x : par[x] = find(par[x]); }
    bool unite(int a, int b) {               // false = already together (this edge makes a cycle)
        a = find(a); b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        par[b] = a; sz[a] += sz[b];
        return true;
    }
};
```

## Kruskal
Sort edges by cost and keep an edge only if `unite` returns true. If fewer than n-1 edges are kept, the graph is not connected.
