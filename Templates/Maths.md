# Maths templates

## Power, inverse, nCr
```cpp
// comb
const ll mod = 1e9 + 7;                      // must be prime for the inverse
ll binpow(ll a, ll b) {
    a %= mod; if (a < 0) a += mod;
    ll res = 1;
    while (b > 0) {
        if (b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}
ll inv(ll a) { return binpow(a, mod - 2); }

struct Comb {                                // n must be smaller than mod
    vector<ll> f, g;
    Comb(int n) : f(n + 1, 1), g(n + 1, 1) {
        for (int i = 1; i <= n; i++) f[i] = f[i-1] * i % mod;
        g[n] = inv(f[n]);
        for (int i = n; i > 0; i--) g[i-1] = g[i] * i % mod;
    }
    ll C(ll n, ll r) { return r < 0 || r > n ? 0 : f[n] * g[r] % mod * g[n-r] % mod; }
};
```
**Trap:** calling `binpow` inside a big loop adds a factor of 30. Compute inverses once.

## Sieve and smallest prime factor
```cpp
// sieve
vector<int> smallestPrime(int n) {           // spf[x] == x means x is prime (x >= 2)
    vector<int> spf(n + 1);
    iota(spf.begin(), spf.end(), 0);
    for (ll i = 2; i * i <= n; i++)
        if (spf[i] == i)
            for (ll j = i * i; j <= n; j += i) if (spf[j] == j) spf[j] = i;
    return spf;
}
vector<pair<int,int>> factorise(int x, const vector<int>& spf) {   // {prime, power}
    vector<pair<int,int>> r;
    while (x > 1) {
        int p = spf[x], c = 0;
        while (x % p == 0) { x /= p; c++; }
        r.push_back({p, c});
    }
    return r;
}
```

## Divisors
```cpp
// divisors
vector<ll> divisors(ll x) {                  // one number, O(sqrt x)
    vector<ll> r;
    for (ll i = 1; i * i <= x; i++)
        if (x % i == 0) { r.push_back(i); if (i != x / i) r.push_back(x / i); }
    sort(r.begin(), r.end());
    return r;
}
vector<vector<int>> allDivisors(int n) {     // for every number up to n, O(n log n)
    vector<vector<int>> d(n + 1);
    for (int i = 1; i <= n; i++)
        for (int j = i; j <= n; j += i) d[j].push_back(i);
    return d;
}
```

`gcd` and `lcm` are built in. `lcm` can overflow, so check sizes first.
