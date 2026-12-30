# Tree templates

## Depth, parent, subtree size
```cpp
// treeinfo
struct TreeInfo {
    vector<int> par, depth, sz, order;       // order: parents before children
    TreeInfo(int root, const vector<vector<int>>& adj)
        : par(adj.size()), depth(adj.size()), sz(adj.size(), 1) {
        order = {root};
        for (size_t i = 0; i < order.size(); i++) {
            int u = order[i];
            for (int v : adj[u]) if (v != par[u]) {
                par[v] = u; depth[v] = depth[u] + 1; order.push_back(v);
            }
        }
        for (int i = (int)order.size() - 1; i > 0; i--) sz[par[order[i]]] += sz[order[i]];
    }
};
```
No recursion, so deep trees are safe. The `v != par[u]` check is what the old Tree BFS was missing, so it never ended.

## Diameter
Farthest node from any node is one end. Farthest from that end is the other.
```cpp
// diameter
pair<int,int> farthest(int s, const vector<vector<int>>& adj) {   // {distance, node}
    vector<int> d(adj.size(), -1), q = {s};
    d[s] = 0;
    for (size_t i = 0; i < q.size(); i++)
        for (int v : adj[q[i]]) if (d[v] == -1) { d[v] = d[q[i]] + 1; q.push_back(v); }
    return {d[q.back()], q.back()};
}
int diameter(const vector<vector<int>>& adj) {                    // in edges
    return farthest(farthest(1, adj).second, adj).first;
}
```

## LCA with binary lifting
```cpp
// lca
struct LCA {
    int L = 20;
    vector<vector<int>> up; vector<int> depth;
    LCA(int root, const vector<vector<int>>& adj) : up(20, vector<int>(adj.size())), depth(adj.size()) {
        vector<int> q = {root};
        up[0][root] = root;
        for (size_t i = 0; i < q.size(); i++)
            for (int v : adj[q[i]]) if (v != up[0][q[i]]) {
                up[0][v] = q[i]; depth[v] = depth[q[i]] + 1; q.push_back(v);
            }
        for (int j = 1; j < L; j++)
            for (size_t v = 0; v < adj.size(); v++) up[j][v] = up[j-1][up[j-1][v]];
    }
    int lift(int v, int k) { for (int j = 0; j < L; j++) if (k >> j & 1) v = up[j][v]; return v; }
    int lca(int a, int b) {
        if (depth[a] < depth[b]) swap(a, b);
        a = lift(a, depth[a] - depth[b]);
        if (a == b) return a;
        for (int j = L - 1; j >= 0; j--) if (up[j][a] != up[j][b]) { a = up[j][a]; b = up[j][b]; }
        return up[0][a];
    }
    int dist(int a, int b) { return depth[a] + depth[b] - 2 * depth[lca(a, b)]; }
};
```

## Rerooting (answer for every node as root)
Example: sum of distances to all nodes. Moving the root from `u` to child `v` brings `sz[v]` nodes closer by 1 and pushes `n - sz[v]` away by 1.
```cpp
// reroot
vector<ll> sumDist(const vector<vector<int>>& adj) {
    int n = adj.size() - 1;
    vector<ll> sz(n + 1, 1), ans(n + 1);
    auto down = [&](auto&& self, int u, int p, int d) -> void {
        ans[1] += d;
        for (int v : adj[u]) if (v != p) { self(self, v, u, d + 1); sz[u] += sz[v]; }
    };
    auto move = [&](auto&& self, int u, int p) -> void {
        for (int v : adj[u]) if (v != p) { ans[v] = ans[u] + n - 2 * sz[v]; self(self, v, u); }
    };
    down(down, 1, 0, 0);
    move(move, 1, 0);
    return ans;
}
```
