## Counting Is Fun [https://codeforces.com/gym/106179/problem/E]

- notice that if 1 is on 1 child and 2 is on another child of root , then we can traverse all childs not having 1 [that includes 2 here for example] , and then we then only need to increment once to pass 1 edge then nothing will obstruct as we already passed 2 edge.
- note the get increment of c, we need 1,2,3 .. c in a path [path from root to any one of the node].
 also note we also need to comeback to root so order can be root|4 1 2 3 |lead for c=4.

- numbers of ways to order for c=n is 2^(n-1).

- now note if we try picking c nodes from leaf, it is be overlapping . 2 leaves can choose all elements in the common path.

> no we can can do is do dfs and for each node pick it always and pick (c-1) from the number of edges from root to this node. this will have unqiue node selection.
### remember if combinations are overlapping , fixing points one by ones and choosing from other like the what we r doing here always enures non overlapping combinations

- now another thing is about picking up positions for others. MOST IMPORTANTLY C+1.cuz if it is the path of this then then minimum number of operation b is not equal to c. 
- picking all the positions rnadomly [(n-1-c)!] doesnt confirms that minimum number of operations is c exectly , BUT CONFIRMS IT IS ATLEAST C.

> now we can use one of the most useful techinques in combinatorics, 
### remember this in combinatroics if f(x) is the ways to get alteast , then to get wyas exactly x we do  f(x)-f(x+1).

> so for answer we just find answer for c and substract what we get for (c+1).



```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

long long binpow(long long a, long long b, long long m) {
    a %= m;
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}

void dfs(vector<vector<ll>>&adj,vector<ll>&factorial,ll cur,ll par,ll c,ll&permu,ll&ans,ll edgetoroot){
    ll mod=998244353;
    if(edgetoroot>=(c-1)){
        ll x=factorial[edgetoroot];
        ll n=(ll)adj.size()-1;
        x=(x*binpow(factorial[c-1],mod-2,mod))%mod;
        x=(x*binpow(factorial[edgetoroot-c+1],mod-2,mod))%mod;
        x=(x*permu)%mod;
        x=(x*factorial[n-1-c])%mod;
        ans=(ans+x)%mod;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,factorial,i,cur,c,permu,ans,edgetoroot+1);
        }
    }
}

void f(vector<ll>&factorial){
    ll n;cin>>n;
    ll c;cin>>c;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    ll permu=1,mod=998244353;
    for(int i=0;i<(c-1);i++){
        permu=(permu*2)%mod;
    }

    ll ansc=0,ansc1=0;
    dfs(adj,factorial,1,-1,c,permu,ansc,-1);
    if(c==n-1){
        ansc1=0;
    }else{
        permu=(permu*2)%mod;
        dfs(adj,factorial,1,-1,c+1,permu,ansc1,-1);
    }
    
    cout<<((ansc-ansc1+mod)%mod)<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/input.txt", "r", stdin);
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    long long k;
    cin>>k;
    vector<ll>factorial={1};
    ll p=1,mod=998244353;
    for(ll i=1;i<=2*1e5;i++){
        p=(p*i)%mod;
        factorial.push_back(p);
    }
    for(int i=0;i<k;i++){
        f(factorial);
    }
}
```