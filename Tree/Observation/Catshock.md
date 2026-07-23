# Catshock [https://codeforces.com/contest/2154/problem/D]

- note that in this question , the end tree must having only nth node and cat on it. So we must break all other other . even nodes on path from 1 to n.
- basic idea, if cant CANT BE here and this node is note in path of 1 to n , break it {we can judge if cat is/isnt here on basis of distance from 1 to this node and number os op 1 we have done}
- if cant CAN BE here and this node is note in path of 1 to n , we need to be careful.

- IT IS UNDETERMISTIC TO TELL IF CAT WILL BE HERE , IF IT POSSIBLE TO BE HERE OR NOT. BE  WE CAN USE A VERY IMPORTANT TRAVERSAL PROPERTY IN TREES.

> VERY IMPORTANT TRAVERSAL PROPERTY IN TREES: ALL THE VARIOUS WAYS TO REACH THE CURRENT NODE FROM START NODE {INCLUDING BACK AND FORETH BETWEEN 2 NODE IN PATHS OR ANYTHING} . ALWAYS THE NUMBER OF STEPS TAKEN IN ANY WAY MUST  BE EITHER ALL ODD OR ALL EVEN. 

> IN GRAPHS IF " ODD CYCLE " , THEN THE NUMBER OF WAYS TO REACH CURRENT NODE FROM START IS BOTH EVEN AND ODD STEPS.


- so if for each node from start see in even/odd steps we reach here , if mvc (number of op1) is same , then just do another op1 then break.

- now breaking alos make sure THE CAT IS ON THE MAIN TREE WITH NODE N, 
- to ensure it just do dfs and start breaking from leafs

- IMPORTANT , this breaking from leafs ensure cat at the end comes back to root . because we want cat to be at end be at n , root is n . BUT CAT DOES START AT N , IF STARTS AT 1.
-  NOW IN DFS DISTANCE FROM 1 TO A NODE MAYBE DIFFERENT FROM N TO NODE {EVEN OR ODD WISE} .

-  SO JUST CHECK PARITY OF DISTANCE FORM  N TO 1 . IF IT IS EVEN , THEN IF DSTTANCE OF A NODE FROM N IS SAME AS DISTANCE OF NODE FROM 1 , ELSE IF DISTANCE BETWEEN 1 AND N IS ODD, THEN IT IS OPPSOITE.


```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

ll dfsini(vector<vector<ll>>&adj,ll cur,ll par){
    if(cur==adj.size()-1){
        return 0;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            ll x=dfsini(adj,i,cur);
            if(x!=-1){
                return x+1;
            }
        }
    }
    return -1;
}

void dfs(vector<vector<ll>>&adj,ll cur,ll par,ll&mc,ll d,bool tr,vector<vector<ll>>&ans){
    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,i,cur,mc,d+1,tr,ans);
        }
    }
    if(par==-1){
        return;
    }
    if(((d%2)==(mc%2))==tr){
        // cout<<1<<endl;
        ans.push_back({1});
        mc++;
    }
    ans.push_back({2,cur});
    ans.push_back({1});
    mc++;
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
    ll mc=0;
    ll x=dfsini(adj,1,-1);
    bool tr=((x%2)==0);
    // cout<<x<<' '<<tr<<endl;
    // cout<<endl;
    vector<vector<ll>>ans;
    dfs(adj,n,-1,mc,0,tr,ans);
    // cout<<endl;
    cout<<ans.size()<<endl;
    for(auto i:ans){
        for(auto j:i){
            cout<<j<<' ';
        }
        cout<<endl;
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
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f();
    }
}
```