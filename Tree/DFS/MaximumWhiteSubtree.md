## Maximum White Subtree [https://codeforces.com/contest/1324/problem/F]
- similiar to maximum path sum . BUT TREE CAN HAVE MULTIPLE PATHS (CAN HAVE FORKS AND SO ON )
- note but note , if we just count child info (how much will each child contribute (0 or +ve)) we wont be able to update children optimal.
- to get answer , we need info of all nodes connect to it include paret node.AND SUM UPP ALL THE OF THEM (WHOLE NUMBER CONTRIBUTION OFCOURSE)
- SO FIRST IN 1 DFS GET FOR EACH NODE GET CHILDEN CONTRIBUTION
- THEN IN ANOTHER DFS , ACCOUNT PARENT VALUE ALONG WITH CHILDREN VALUES TO GET VALUE FOR EAC NODE

> IT IS ALSO CALLED REROOTING PROBLEM.
> FIRDT WE DO ANSWER FOR ROOTED TREE [ONLY ROOT WILL HAVE CORRECT ANSWER BECAUSE EVERYTHING ELSE IS ITS CHILDREN , BUT REST REQUIRE THEIR PARENT TO BE THIER CHILDREN]
> THEN FOR CURRENT ROOT , TO GET ANSWER FOR ITS CHILDREN , ONE BY ONE MAKE THIS CUURENT , CHILD OF ONE OF ITS CURRENT; TAKE TOTAL VALUE FROM REST OF THE CHILDREN AND ALONG WITH CURRENT NODE VALUE AND SEND IT TO CHILD WE ARE "REROOTING TO". then we cant just use the stored value to use value of all the other children of that child node.

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

ll dfs1(vector<vector<ll>>&adj,vector<ll>&a,vector<ll>&thisval,ll cur, ll par){
    ll val=0;
    if(a[cur]==0){
        val=-1;
    }else{
        val=1;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            val+=dfs1(adj,a,thisval,i,cur);
        }
    }
    thisval[cur]=max(0LL,val);
    return max(0LL,val);
}

void dfs2(vector<vector<ll>>&adj,vector<ll>&a,vector<ll>&ans,vector<ll>&thisval,ll cur, ll par,ll pval){
    ll t=0,curc=0;
    if(a[cur]==0){
        curc+=-1;
    }else{
        curc+=1;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            t+=thisval[i];
        }
    }
    ans[cur]=pval+t+curc;
    for(auto i:adj[cur]){
        if(i!=par){
            dfs2(adj,a,ans,thisval,i,cur,max(0LL,pval+curc+t-thisval[i]));
        }
    }
}

void f(){
    ll n;cin>>n;
    vector<ll>a={9};
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<ll>ans(n+1,-1),thisval(n+1,-1);
    dfs1(adj,a,thisval,1,-1);
    dfs2(adj,a,ans,thisval,1,-1,0);
    for(int i=1;i<=n;i++){
        cout<<ans[i]<<' ';
    }
    cout<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/input.txt", "r", stdin);
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    f();
}
```