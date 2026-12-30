# Yet Another Real Number Problem
[2035D](https://codeforces.com/problemset/problem/2035/D) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** store each number as (odd part, how many 2s). The real value is too big to store, but once it is more than 1e9 it always wins, so we never need the exact value.

<!-- used:start -->
**Used in**
- [Maths / Modulo and Remainders](../Topics/Maths/Modulo/Questions.md#compare-first-mod-later): Compare first, mod later
- [Maths / Precision](../Topics/Maths/Precision/Questions.md#number-too-big-to-store): Number too big to store
- [Stack and Set / Stack](../Topics/Stack-and-Set/Stack/Questions.md#remove-what-can-never-be-useful-again): Remove what can never be useful again
<!-- used:end -->

## Statement
Take i<j with b[i] even: divide b[i] by 2 and multiply b[j] by 2. Any number of times. Find the max sum for **every prefix**, mod 1e9+7.

n<=2e5, a[i]<=1e9

## Full logic
1. If an element gives away one 2, it is best to give all of them, to the same place. So think of the elements as (odd part t, twos p).
2. Should the old element (x,y) give its y twos to the new one with current value V=t*2^p?
    - loses x*2^y-x = x*(2^y-1)
    - gains V*2^y-V = V*(2^y-1)
    - so it is good exactly when **x<=V**
3. For each prefix, the new element is the last one. Check the old elements from right to left with a **stack**: if x<=V take its twos, and pop it. Its odd part x stays in the sum for ever.
4. If x>V stop. The ones further to the left are already not useful to this one either: they didn't give their twos to x, which is bigger.
5. After taking, V is bigger, so check the next one with the **new** V.
6. **V becomes too big to store.** x is at most 1e9. So if p>=30 or V>=1e9, every old element will satisfy x<=V. Then take all without comparing.
7. The sum is kept mod 1e9+7: subtract the old value x*2^y and add x, then add the new value t*2^p. The comparing is always done before the mod, a number after mod can't be compared.
8. Every element is popped once. TC = O(n) after making the powers of 2.

**Example:** 1 2 3. For 3: the 2 is (1,1), 1<=3 so take it. 3*2+1+1 = 8.

## What went wrong
Calculated how many twos are needed only once from a[i]. But V grows after each element that is taken, so the check has to be done again every time.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/135609): same stack. It also says that after about 30 twos the number is more than 1e9, so it takes everything.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(vector<long long>&ptwo,vector<long long>&ptwo32){
    long long n;cin>>n;
    vector<long long>a;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
    }
    long long ans=0,mod=1e9+7;
    stack<pair<long long,long long>>st;
    for(int i=0;i<n;i++){
        long long t=a[i],pcur=0;
        t=a[i];
        while(t%2==0){
            pcur++;
            t=t/2;
        }
        bool tr=false;
        while(!st.empty()){
            auto [x,y]=st.top();
            if(!tr){
                if(x<=t*ptwo32[pcur]){
                    pcur+=y;
                    ans=(((ans+mod-((x*ptwo[y])%mod))%mod)+x)%mod;
                    st.pop();
                }else{
                    break;
                }
                if(pcur>=30){
                    tr=true;
                    continue;
                }else if(1e9<=ptwo32[pcur]*t){
                    tr=true;
                    continue;
                }
            }else{
                pcur+=y;
                ans=(((ans+mod-((x*ptwo[y])%mod))%mod)+x)%mod;
                st.pop();
            }
        }
        st.push({t,pcur});
        ans=(ans+(t*ptwo[pcur])%mod)%mod;
        cout<<ans<<' ';
    }
    cout<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    vector<long long>ptwo(7*1e6);
    vector<long long>ptwo32(33);
    long long p=1,mod=1e9+7,x=1;
    for(int i=0;i<7*1e6;i++){
        if(i!=0){
            p=(p*2)%mod;
        }
        if(i<=32){
            ptwo32[i]=x;
            x=x*2;
        }
        ptwo[i]=p;
    }
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f(ptwo,ptwo32);
    }
}
```
</details>
