## Wildflower [https://codeforces.com/contest/2117/problem/F]
- subtree having root v , is the whole tree from root v to leaf [not including parent of the root]
- we can assign eiter 1/2 to nodes, so there can be atmost 2 leafs
- tree with 1 leaf -> 2^(number of nodes)

- consider the only node with 2 children
        lets say out of 2 children , the minimum number of nodes in the subtree of children is x
            and other y such that y>x.
            at leafs -> 2,1 [must]; from leafs till (x-1) nodes 2,2 => cuz we wanna maintain the subtree sum , anything else will cause some subtree to be equal to some other.

            now the left (y-x) nodes in the child with more number of nodes can be filled with anything as other child cant be filled [value cant be incremented]

            -> NOTE IF 1 IS ON SMALLER CHILD THEN THIS WILL BE FOLLOWED , BUT IF 2 IS ON SMALLER CHILD THEN (Y-X-1) COULD BE ANYTHING . BEACUSE LETS SAY X=2 ;->(SHORTER) 2,2,2 ; (LONGER)1,2,2,_,_ => ONE AT FIRST BLANK CUZ THEM TO BE EQUAL , SO PUT 2 THERE

            > EVERYTHING FROM THE NODE WITH 2 CHILDREN TO ROOT CAN BE ANYTHING



```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

ll dfs(vector<vector<ll>>&adj,ll cur, ll par,ll&ans,ll&ex){
    vector<ll>v;
    ll maxi=0;
    for(auto i:adj[cur]){
        if(i!=par){
            ll x=dfs(adj,i,cur,ans,ex);
            maxi=max(x,maxi);
            v.push_back(x);
        }
    }
    if(v.size()==2){
        ll rem=abs(v[0]-v[1]);
        ll mod=1e9+7,p=1;
        for(int i=0;i<rem;i++){
            p=(p*2)%mod;
        }
        ans=p;
        p=1;
        for(int i=0;i<(rem-1);i++){
            p=(p*2)%mod;
        }
        ans=(ans+p)%mod;
        ex=(ll)adj.size()-1-(v[0]+v[1]);
    }
    return maxi+1;
}

void f(){
    long long n;cin>>n;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    ll leaf=0;
    for(int i=2;i<=n;i++){
        if(adj[i].size()==1){
            leaf++;
        }
    }
    if(leaf>2){
        cout<<0<<endl;
        return;
    }
    ll ans=-1,ex=n;
    dfs(adj,1,-1,ans,ex);
    ll mod=1e9+7;
    if(ans==-1){
        ll p=1;
        for(int i=0;i<ex;i++){
            p=(p*2)%mod;
        }
        ans=p;
    }else{
        ll p=1;
        for(int i=0;i<ex;i++){
            p=(p*2)%mod;
        }
        ans=(ans*p)%mod;
    }
    cout<<ans<<endl;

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
    for(int i=0;i<k;i++){
        f();
    }
}
```