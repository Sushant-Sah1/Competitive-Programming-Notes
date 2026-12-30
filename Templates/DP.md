# DP templates

## Knapsack
Which one to use: [Topics/Knapsack](../Topics/Knapsack.md)
```cpp
// knapsack
ll knap01(int W, const vector<int>& w, const vector<ll>& v) {          // each item once
    vector<ll> dp(W + 1);
    for (size_t i = 0; i < w.size(); i++)
        for (int j = W; j >= w[i]; j--) dp[j] = max(dp[j], dp[j-w[i]] + v[i]);
    return dp[W];
}
ll knapAny(int W, const vector<int>& w, const vector<ll>& v) {         // any number of times
    vector<ll> dp(W + 1);
    for (size_t i = 0; i < w.size(); i++)
        for (int j = w[i]; j <= W; j++) dp[j] = max(dp[j], dp[j-w[i]] + v[i]);
    return dp[W];
}
ll knapCnt(int W, const vector<int>& w, const vector<ll>& v, const vector<int>& cnt) {  // at most cnt[i]
    vector<ll> dp(W + 1);
    for (size_t i = 0; i < w.size(); i++)
        for (ll left = cnt[i], b = 1; left > 0; b *= 2) {
            ll take = min(b, left); left -= take;
            for (ll j = W; j >= w[i] * take; j--) dp[j] = max(dp[j], dp[j - w[i]*take] + v[i] * take);
        }
    return dp[W];
}
```
Only "can I reach this sum": `bitset<MAXN> dp; dp[0] = 1; for (x) dp |= dp << x;`

## LIS in O(n log n)
```cpp
// lis
int lis(const vector<ll>& a) {               // strictly increasing
    vector<ll> t;                            // t[i] = smallest last value of a sequence of length i+1
    for (ll x : a) {
        auto it = lower_bound(t.begin(), t.end(), x);   // upper_bound for non-decreasing
        if (it == t.end()) t.push_back(x); else *it = x;
    }
    return t.size();
}
```
**Trap:** `t` is not the actual sequence, only its length is right.

## LCS
```cpp
// lcs
string lcs(const string& a, const string& b) {
    int n = a.size(), m = b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            dp[i][j] = a[i-1] == b[j-1] ? dp[i-1][j-1] + 1 : max(dp[i-1][j], dp[i][j-1]);
    string r;
    for (int i = n, j = m; i > 0 && j > 0; ) {
        if (a[i-1] == b[j-1]) { r += a[i-1]; i--; j--; }
        else if (dp[i-1][j] >= dp[i][j-1]) i--;
        else j--;
    }
    reverse(r.begin(), r.end());
    return r;
}
```
