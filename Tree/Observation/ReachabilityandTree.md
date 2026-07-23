## Reachability and Tree [https://codeforces.com/contest/2112/problem/D]

- at begining i was trying to move around the arrows for different sets of node [GETTING NOWHERE]
> I WAS TRYING TO  TRYING TO DIRECTLY GET AN ANSWER [WRONG], TRY REACHING AN ALTERNATIVE STATE=> INSTEAD OF DIRECTLY TRYING TO GET N REACHABLITY, CAN I GET SOMETHING SIMPLER 

- for tree with n nodes , having (n-1) edges , can we make edges directly such that we have exectly (n-1) reachablity ??
- YES WE CAN , alternative nodes having all edges such that one of them have all edges going in and other have edges such that all going out.

- now how do we get 1 more rechabilty by changing edges from this.
- basic case => node->{intermediate}<-{leaf} ; change to node<-node<-{intermediate}<-{leaf} OR
                node<-{intermediate}->{leaf} ; change to node->node->{intermediate}<-{leaf}

                    NOTE THAT INTERMEDIATE CAN ONLY HAVE 2 NODES [1 COONECTING TO LEAF AND OTHER TO NODE , ANY OTHER EDGE IN THE RESPECTIVE DIRECTION ON BASIS OF DIRECTION OF EDGES OF INTERMEDIATE WILL ALWAYS CONTRIBUTE ALSO CAUSING NOT GETTING N REACHABLITY]

- in solving first i got it wrong cuz it is a specific ,case

- GENRAL CASE => A {node [ALL EDGES OUT]} -> {intermediate} -> B {node [ALL EDGES IN]} 
            => THIS CONFIGURATION ALWAYS HAVE 2 REACHABLITY => NOW ON THE 2 SUBTREES , A AND B , WE CAN HAVE DIRECT EDGES FROM THEM IN SUCH A WAY THAT ALTERNATIVE NODES ARE SUCH THAT ONE IS ALL EDGES DIRECTED IN AND OTHER HAVE ALL EDGES DIRECTED OUT
        



```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

void dfs(vector<vector<ll>>&adj,vector<vector<ll>>&in,ll cur,ll par,bool tr){
    for(auto i:adj[cur]){
        if(tr){
            in[i].push_back(cur);
        }
        if(i!=par){
            dfs(adj,in,i,cur,!tr);
        }
    }
}

void f(){
    long long n;cin>>n;
    vector<vector<ll>>adj(n+1),in(n+1),out(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[v].push_back(u);
        adj[u].push_back(v);
    }
    bool tr=false;
    for(int i=1;i<=n;i++){
        if(adj[i].size()==2){
            tr=true;
            dfs(adj,in,adj[i][0],i,true);
            in[adj[i][1]].push_back(i);
            dfs(adj,in,adj[i][1],i,false);
            break;
        }
    }
    if(!tr){
        cout<<"No"<<endl;
        return;
    }
    cout<<"Yes"<<endl;
    for(int i=1;i<=n;i++){
        for(auto j:in[i]){
            cout<<i<<' '<<j<<endl;
        }
    }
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