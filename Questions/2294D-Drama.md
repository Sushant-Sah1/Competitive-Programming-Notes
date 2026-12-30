# Drama
[2294D](https://codeforces.com/problemset/problem/2294/D) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** OR of a prefix only grows. So find the smallest prefix whose OR beats the OR of the rest, by fixing the highest bit where it wins.

<!-- used:start -->
**Used in**
- [Bitwise / OR](../Topics/Bitwise/OR/Questions.md#prefix-or-only-grows-so-find-where-it-wins): Prefix OR only grows, so find where it wins
- [Bitwise / Bitmasking](../Topics/Bitwise/Bitmasking/Questions.md#least-elements-needed-to-cover-some-bits): Least elements needed to cover some bits
<!-- used:end -->

## Statement
You can rearrange a. For each i from 1 to n-1, b[i] = (OR of first i elements) - (OR of the rest). Find the maximum possible number of i with b[i]>0.

n<=1e5, 0<=a[i]<2^7

## How to identify
- a[i]<128 but n is 1e5. So work with the values (only 128) and not with the elements.
- OR is compared, so look at the highest bit where the two sides differ

## Full logic
1. When i increases, the prefix OR only grows and the OR of the rest only shrinks. So once b[i]>0, all the next ones are also >0.
2. So we need the smallest prefix whose OR is bigger than the OR of the rest. If its size is s then answer is n-s.
3. Two numbers are compared at the highest bit where they differ. Let that bit be j: the prefix has bit j and the rest does not.
    - so **all** the elements having bit j must be in the prefix. Count = `bithas[j]`
    - for bits higher than j the prefix must not lose, so it must have every higher bit that is present in the total OR
4. Elements having bit j already give some higher bits (`already`). The higher bits still missing are `ex`.
5. Need the least number of extra elements to cover `ex`. Precompute `minreq[m]` = least number of elements whose OR is exactly m, for all 128 masks. Then take the minimum `minreq[m]` over the masks m which contain `ex`.
6. Answer = max over j of `n-bithas[j]-minimum extra`. If no j works it is 0.

**Why the extra elements are never counted twice:** an element with bit j has all its higher bits in `already`, so it covers nothing of `ex`. The least count never needs it.

**Example:** a = 6 10 3 (0110, 1010, 0011). Take j=3: only 10 has it, no higher bits needed. So s=1 and answer = 3-1 = 2.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/159570): same idea.

<details><summary><b>Code</b> (your accepted code, debug lines removed)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    long long n;cin>>n;
    vector<ll>a;
    map<ll,ll>mp;
    ll tor=0;
    vector<ll>bithas(8,0),bitorval(8,0);
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
        mp[x]++;
        tor=tor|x;
        ll indx=0;
        ll t=x;
        while(x>0){
            if(((x&1)==1)){
                bithas[indx]++;
                bitorval[indx]|=t;
            }
            x=x/2;
            indx++;
        }
    }
    ll sizeval=128;
    vector<bool>avail(sizeval,false);
    vector<ll>minreq(sizeval,LLONG_MAX);
    for(auto i:mp){
        for(int j=0;j<sizeval;j++){
            if(avail[j]){
                avail[j|i.first]=true;
                minreq[j|i.first]=min(minreq[j|i.first],1+minreq[j]);
            }
        }
        avail[i.first]=true;
        minreq[i.first]=min(minreq[i.first],1LL);
    }
    ll ans=0,mustmk=0,p=1<<7;
    for(int j=6;j>=0;j--){
        mustmk+=p;   // all the bits higher than j
        p=p/2;
        ll req=bithas[j];
        if(req==0){
            continue;
        }
        ll already=(tor&bitorval[j])&mustmk;
        ll ex=(mustmk&tor)^already;
        ll minia=LLONG_MAX;
        if(ex!=0){
            for(ll i=1;i<sizeval;i++){
                if((ex&i)==ex){
                    minia=min(minia,minreq[i]);
                }
            }
        }else{
            minia=0;
        }
        if(minia!=LLONG_MAX){
            ans=max(ans,n-req-minia);
        }
    }
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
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
</details>
