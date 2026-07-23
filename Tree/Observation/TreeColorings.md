## Tree Colorings [https://codeforces.com/contest/2112/problem/E]

- for a subtree if root is b or y , the whole subtree must be b or y.
- if root of a subtree is green , multiple possiblities.

- as per the question root of whle tree must be green

- root with x children [this main root must always be green], let the total assignemnts for each child is c1,c2,c3..cx ; then total assignments is c1*c2*c3...*cx.

- also try to attach this tree to node making that node  root of the whole tree.
> NOTE HERE CUZ THE COUNT ONLY CONSIDERS THIS ROOT CAN HAVE ONLY GREE, BUT IF WE VERY TO MAKE IT NOT ROOT , THEN IF CAN MUST ALSO INCLUDE 2 MORE ASSIGNMENTS, ALL BLUE AND ALL YELLOW
hence this make the number of assingments x+2 , where x is the number of assignemnts for the tree before attahcing it to another node.

- observe we can never have even number of assignements cuz 1 node only has 1 assignement and adding other increase by 2 , making it even and multiplying trees being connected , as each tree contributes  odd ways . result is always odd.

> from all this we notice we can make a tree with required assingments with knowledge of smaller[previous assingments]   HENCE WE CAN USE DP.

- we use 2 dp , one giving exect answer [minimum number of nodes required for given assingment {with root}] and other dppropogate , [giving minimum number of nodes required for non root , will be used as child for topmost root]

- becuase attacking tree node ot a single node , we must include all b and all y assignments hence dppropogate[i]=dp[i-2]; (good  starting point)
- now we can also get assignments by multipling children , so the product of children must be equal to required assingment , so children ways of assignemnt must be factors of the requried assignemtn {we ustilmately add these children node as they  children to topmost root}.

- note that root doesnt affect count , it just  attaches children , so dp[i]=1+dppropogate[i]


## IMPORTANT TECHNIQUE TO REMEMBER , CAN WE USE SOMETHING TO CREATE SOMETHING ELSE {SOMEWHAT SIMILAR TO TECHINQUE IN CONSTRUCTIVE ALGORITHM}



### edutorial solution (better language)
https://codeforces.com/blog/entry/144148

==================================================
EDITORIAL
==================================================


--------------------------------------------------
KEY OBSERVATION
--------------------------------------------------

If a vertex is NOT green, its entire subtree must be
colored the same color. For example, if a vertex is
blue and it has a green or yellow descendant, then the
root is unreachable from that descendant without
passing through the blue vertex.

Green vertices, on the other hand, impose NO
additional constraints.


--------------------------------------------------
INVERSE PROBLEM: COUNTING BEAUTIFUL COLORINGS
--------------------------------------------------

Using the observation above, we first explore the
inverse of the original problem: given a tree, count
the number of beautiful colorings. This can be solved
with dynamic programming.

Let cnt[v] be the number of ways to color the subtree
rooted at vertex v, assuming v itself is green.

Since v is green, each of its children can be colored
in any color:

  - If a child u is GREEN, there are cnt[u] ways to
    color its subtree.

  - If u is BLUE or YELLOW, there is only ONE way to
    color its subtree.

So the total number of colorings for child u is
cnt[u] + 2.

Because each child subtree can be colored
independently:

  cnt[v] = (cnt[u1] + 2)(cnt[u2] + 2) ... (cnt[uk] + 2)

where u1, u2, ..., uk are the children of v.


--------------------------------------------------
SOLVING THE ORIGINAL PROBLEM
--------------------------------------------------

The formula above shows that the number of colorings
of a tree depends SOLELY on the number of colorings of
its child subtrees. This lets us solve the original
problem with the following DP.

Let dp[m] be the MINIMUM number of vertices in a tree
with exactly m beautiful colorings.

Since the number of colorings of a tree is the product
of the colorings of its child subtrees, we iterate
over the number of colorings of the LAST subtree,
denoted x. Then:

  dp[m] = min over all divisors x of m of
          ( dp[m/x] + dp[x] - 2 )

Note that x must be a DIVISOR of m. To speed this up,
we can iterate over either x up to sqrt(m) or m/x up
to sqrt(m).

This yields a solution with time complexity
O(M * sqrt(M)), where M is the maximum number of
colorings we need to consider. This is enough to get
AC.


--------------------------------------------------
SPEEDING UP TO O(M log M)
--------------------------------------------------

We can do better. For every integer x from 1 to M,
prepare the list of its divisors as follows: iterate
over each divisor d and append it to the divisor lists
of 2d, 3d, 4d, ...

Each integer d is processed in O(M / d), so in total:

  sum from d = 1 to M of (M / d)  =  O(M log M)

because this is the harmonic sum (multiplied by M).

==================================================


```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; 


void f(vector<ll>&dp){
    long long n;cin>>n;
    cout<<dp[n]<<endl;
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


    vector<ll>dp(5*1e5+1,-1);
    vector<ll>dppropogate(5*1e5+1,1e9);
    dp[1]=1;
    dp[3]=2;
    dppropogate[3]=1;
    for(ll i=5;i<=5*1e5;i+=2){

        dppropogate[i]=dp[i-2];
        for(ll j=3;j*j<=i;j+=2){
            if((i%j==0)){
                ll d1=j,d2=(i/j);
                if(d1%2==1 && d2%2==1){
                    dppropogate[i]=min(dppropogate[i],dppropogate[d1]+dppropogate[d2]);
                }
            }
        }

        dp[i]=1+dppropogate[i];
    }
    for(int i=0;i<k;i++){
        f(dp);
    }
}
```