## Maximum Gain Walk [https://codeforces.com/gym/663466/problem/E]
- we dont wanna pick random far away points -> increases overhead in travelling
- want to travel to points sequenctially one after another and avoid unnecassry travel => use path as less as possible
- observe can travel atmost 2 times
- wanna travel to a vertex if travelling to it oneway/ coming bback to travel to another node gives +ve value

> wanna travel " ONLY IF IT GIVES +VE VALUE "

- similiar to maximum path sum .
- like maximum path sum , there is a check if we wanna go to child in 1 way or 2 way , if travelling that value gives +ve.
- here we wanna traverse a path if it gives us total +ve val for traversal.
- also note that if we r going to one child of a subtree , we might also wanna travel to other child as well , so wanna return from the child
- if we r at a node , we can do 2 things , not return to parent (one way trip from parent , no return trip reduction);  return to parent to travel to another child of ancestor (two way trip,return ttrip return;)
- so at each node compute maximum value if u can do one way trp to this node form parent / 2 way trip to this node from parent.
- for 2 way trip , take sum of 2 way trips from all child of current , add current val and also 2*reduce value to travel from parent to current node
- for 1 way trip , take maximum of 2 way from few children + 1 way to a different child , include current node value and 1* reduce value to travel from parent to current node

> BE CAREFUL IN FINAL RETURN VALUE
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;

pair<ll,ll> dfs(vector<vector<pair<ll,ll>>>&adj,vector<ll>&val,ll cur,ll par,ll way){
    vector<pair<ll,ll>>ntw,ptw;
    for(auto i:adj[cur]){
        if(i.first!=par){
            auto [twval,owval]=dfs(adj,val,i.first,cur,i.second);
            if(owval>0){
                if(twval>0){
                    ptw.push_back({twval,owval});
                }else{
                    ntw.push_back({twval,owval});
                }
            }
        }
    }
    ll twr=0;
    for(auto i:ptw){
        twr+=i.first;
    }
    ll owr=0;
    for(auto i:ptw){
        owr=max(owr,twr-i.first+i.second);
    }
    for(auto i:ntw){
        owr=max(owr,twr+i.second);
    }
    twr+=val[cur];
    owr+=val[cur];
    if(way==-1){
        return {twr,owr};
    }
    twr-=2*way;
    owr-=way;
    return {twr,owr};
}

void f(){
    long long n;cin>>n;
    vector<ll>val={-1};
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        val.push_back(x);
    }
    vector<vector<pair<ll,ll>>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        ll w;cin>>w;
        adj[u].push_back({v,w});
        adj[v].push_back({u,w});
    }
    ll s;cin>>s;
    auto [twr,owr]=dfs(adj,val,s,-1,-1);
    cout<<max(twr,owr)<<endl;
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