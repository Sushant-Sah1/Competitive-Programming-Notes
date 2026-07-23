## Root was Built by Love, Broken by Destiny [https://codeforces.com/contest/2127/problem/D]

- notice that there should be no cycles. graph without cycles, TREE.

- also try setting up a tree with multiple nodes, u will observe that if given a node with ajacent nodes which have adjacent node {apart from node we r observing} , then that node can have atmost 2 of these adjacent nodes or less there paths will cross. AND THESE MUST BE KEPT AT EITHER ENDS OF THE CURRENT NODES LIKE IN THE IMAGE

![alt text](image-1.png)

- nodes adjacent to node being observed , which have no nodes adjacent to them apart from the observed node are kept in between. => note these r leaf nodes
- observe these nodes can be arranged in (x!) ways where x is count of these leaf nodes for each of such nodes nlike observed.

- ALSO SEE THAT FOR GIVEN TREE THERE CAN ONLY BE 1 MAIN LONG PATH CONNECT THE NODES LIKE WE R OBSERVING . IF IT EXISTS IN THE TREE, WHATEVER COUNT WE GET , WE MUTLIPLY IT BY, CUZ WE JUST FLIP THIS PATH =>\/\/\ => /\/\/ OR ANYTHING , AS THESE WILL ALSO CONTRIBUTE TO COUNT CUZ POSITION ALONG RIVER IS DIFFERENT . IIF IT IS NOT THERE , THEN WE CANT FLIPPING JUST GIVES THE SAME ANSWER.

- SO FIRST FIND ALL THE LEAVES.
- see if there exist a NON LEAF NODE ADJACENT WITH HAVING OTHER NODES CONNECTED TO IT.[ THIS TELLS IF THERE IS A MAIN LONGEST PATH IS THERE OR NOT]
- FOR ALL NODES [YES THIS INCLUDE LEAFS, BUT NOTE THAT THEY WILL ALSO GIVE 0! = 1 NO CHANGE], DO X!, WHERE X IS COUNT OF ADJACENT LEAFS.

ALSO BECAUS WE CAN CHANGE THE BANKS , JUST MUTLIPLE EN ANSWER BY 2.

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 


void f(){
    long long n;cin>>n;
    ll m;cin>>m;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<m;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    if(m!=n-1){
        cout<<0<<endl;
        return;
    }
    vector<bool>leaf(n+1,false);
    for(int i=1;i<=n;i++){
        if(adj[i].size()==1){
            leaf[i]=true;
        }
    }
    bool tr=false;
    vector<ll>cl(n+1,0),cnl(n+1,0);
    for(int i=1;i<=n;i++){
        for(auto j:adj[i]){
            if(leaf[j]){
                cl[i]++;
            }else{
                cnl[i]++;
                if(cnl[i]>2){
                    cout<<0<<endl;
                    return;
                }
            }
        }
        if(!leaf[i] && cnl[i]>0){
            tr=true;
        }
    }
    ll ans=1,mod=1e9+7;
    for(int i=1;i<=n;i++){
        ll p=1;
        for(int j=1;j<=cl[i];j++){
            p=(p*j)%mod;
        }
        ans=(ans*p)%mod;
    }

    if(tr){
        ans=(ans*2)%mod;
    }
    
    ans=(ans*2)%mod;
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