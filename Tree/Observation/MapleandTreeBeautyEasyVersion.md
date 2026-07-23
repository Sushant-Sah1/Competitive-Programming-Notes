# Maple and Tree Beauty (Easy Version) [https://codeforces.com/contest/2138/problem/C1]

- lenght of the longest common subsequnce is atmax the lenght of the lead with least distance from root.

- we wanna include nodes closest to root , for path from root to respective leaf cuz , if we choose further nodes , it is possible that nodes end up splitting to multiple children so we need to colour all these children with same color ,increasing the need for colour to match up with the subsequences. not ideal ,CUZ IF IT IS POSSIBLE TO INCREASE VALAUE OF SUBSEQUENCE WITH LEAST USE OF COLOUR , IT IS BEST CUZ REST OF IT CAN BE USED FOR INCREASE SUBSEQUNCE EVEN FURTHER.

- ultimately notice that we need to colour all nodes at same depth . and because longest common subsequnce can be least depth , we ultimately have to colour each level till least depth level such that all levels have same colour,

- so for checkign if we can get longest common subseqeqnces maximum value {least distance from root} , we need to check can we accomodate the number of nodes in each level that is separate them in 2 groups such that sum of nodes of each group dont exceed maximum group value {that is number nodes that can be white or black for respective group }          => subset sum problem.  {easy to do}

- now what if if we cant distribute then  what ? 
![alt text](image.png)

- note as per image any tree and given count of black(x) and white(n-x) can be set as this , note that at worstonly 1 level can have mutliple colours , so if we just remove tht level , all the other levels can be set such that at each level all nodes have same colour

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 

ll dfs(vector<vector<ll>>&adj,ll cur,ll par,ll d,vector<ll>&depths){
    // cout<<"Cur->"<<cur<<' '<<par<<' '<<d<<endl;
    if(d>(ll)depths.size()){
        depths.push_back(0);
    }
    depths[d-1]++;
    ll mini=1e9;
    for(auto i:adj[cur]){
        if(i!=par){
            mini=min(mini,dfs(adj,i,cur,d+1,depths));
        }
    }
    // cout<<"c->"<<cur<<' '<<mini<<endl;
    if(mini==1e9){
        return 1;
    }
    return mini+1;
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<vector<ll>>adj(n+1);
    for(int i=2;i<=n;i++){
        ll p;cin>>p;
        adj[p].push_back(i);
        adj[i].push_back(p);
    }
    // }
    vector<ll>depths;
    ll md=dfs(adj,1,-1,1,depths);
    ll t=0;
    for(int i=0;i<md;i++){
        t+=depths[i];
    }
    vector<ll>dp(k+1,false);
    dp[0]=true;
    ll maxc=0;
    for(ll i=0;i<md;i++){
        ll v=depths[i];
        for(ll j=k;j>=v;j--){
            if(dp[j-v]){
                dp[j]=dp[j-v];
                maxc=max(maxc,j);
            }
        }
    }
    if((t-maxc)<=(n-k)){
        cout<<md<<endl;
    }else{
        cout<<(md-1)<<endl;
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