## Cherry Tree [https://codeforces.com/contest/2184/problem/F]

- as per question , we wanna drop cherries , with shakes in mutliples of 3.

- note if we dont shake the root of a subtree, then we need to shake the children of the root or do the same for some of the children root.
- CANT SHAKE ROOT AND FEW CHILDREN.

- for a subtree if we know ways to shake all cherry for each child. WE CANA DETERMINE WAYS TO SHAKE ALL CHERRIES OF THE SUBTREE USING COMBINATIONS OF WAYS {MUST PICK 1 WAY FOR EACH CHILD}.=> using knapsack {can/cant}. 

- dp

- also note that we need shakes in mutliples of 3 , we do knapsack with od 3. 0 means divisible by 3.

- note cherries in each subtree can be dropped by 1 way also.

- after determining ways to drop cherry for given subtree, send it to parent to determne ways it can drp cherries.

- for answer if main root can drop  cherries in 0 {ways mutliple of 3} answer is true else false.

- note in implementtion for non leave , used inital as {true, false , false} as doing knapsack on it by first child only put the first child config, rest just does ways  including all the children till then.
- for leaf return {false, true, false}.

> FOR DP : IF WE WANNA FIND ANSWER FOR GIVEN STATE , WHAT INFO DO WE NEED FROM PREVIOUS STATES ; FOR EACH STATE WE SHOULD STORE THAT INFO.


# CAREFUL IN CHECKING FOR LEAFS, IT MUST HAVE ONLY 1 ADJACENT ELEMENT AND PAR!=-1

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

vector<bool> dfs(vector<vector<ll>>&adj,ll cur,ll par){
    if(adj[cur].size()==1 && par!=-1){
        return {false,true,false};
    }
    vector<bool>v={true,false,false};
    for(auto i:adj[cur]){
        if(i!=par){
            // cout<<cur<<' '<<i<<' '<<par<<endl;
            vector<bool>t=dfs(adj,i,cur);
            vector<bool>temp(3,false);
            for(int j=0;j<3;j++){
                for(int k=0;k<3;k++){
                    temp[(j+k)%3]=temp[(j+k)%3] || (v[j] && t[k]);
                }
            }
            v=temp;
        }
    }
    v[1]=true;
    return v;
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
    vector<bool>ans=dfs(adj,1,-1);
    if(ans[0]){
        cout<<"Yes"<<endl;
    }else{
        cout<<"No"<<endl;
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