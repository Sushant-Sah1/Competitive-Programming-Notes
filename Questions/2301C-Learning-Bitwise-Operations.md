# Learning Bitwise Operations
[2301C](https://codeforces.com/problemset/problem/2301/C) | Rating: 1300 | Status: solved

> [!IMPORTANT]
> **Main object:** divide and conquer on bits. Split into has and not has for the highest bit, and solve each group separately for the next bit. Each element is in only one group, so it is just n*20.

<!-- used:start -->
**Used in**
- [Bitwise / Bitwise Basics](../Topics/Bitwise/Basics/Questions.md#build-the-number-bit-by-bit-from-the-highest-bit): Build the number bit by bit from the highest bit
- [Problem Solving / Divide and Conquer](../Topics/Problem-Solving/Divide-and-Conquer/Questions.md#split-by-the-highest-bit-then-ask-the-same-question-again): Split by the highest bit, then ask the same question again
<!-- used:end -->

## Statement
Penalty of some numbers = (OR of all) - (AND of all). Choose exactly k numbers from the array so that the penalty is the smallest.

2<=k<=n<=2e5, a[i]<2^20

## How to identify
- OR and AND work on each bit separately, so look at one bit at a time
- we want the smallest, so the highest bit has to be decided first
- after deciding a bit, the elements split into 2 groups and the same question comes again in each: [divide and conquer](../Topics/Problem-Solving/Divide-and-Conquer/Theory.md)

## Full logic
1. **When is a bit in the penalty?** Look at one bit in the chosen k numbers.
    - all have it: OR has it and AND also, so it is cancelled
    - none has it: it is in neither of them
    - some have it and some don't: OR has it and AND doesn't, so **it is in the penalty**

2. So to remove a bit, take all the k numbers from those which have it, or all from those which don't.

    ![ways to remove a bit](../images/2301C-remove.png)

3. **Highest bit first.** 2^x is bigger than all the lower bits together (they add up to 2^x-1). So if bit x can be removed, always remove it, whatever happens in the lower bits.

4. At each bit divide the elements into has and not has. If a group has at least k elements, we can choose all k from it and this bit is gone. Then go to the next bit with only this group.

    ![one group is enough](../images/2301C-one.png)

5. **Both groups have at least k:** the bit is gone in both ways, and we don't know which one is better later. So solve both separately and take the min.

    ![solve both separately](../images/2301C-both.png)

6. **Both have less than k:** we have to pick from both groups, so this bit is in the penalty for sure. Add 2^x and go to the next bit with **all** the elements together.

    ![k needs both groups](../images/2301C-cross.png)

7. No bits left: return 0.

**Example:** 4 6 8 10 11 13 with k=2

![the complete recursion](../images/2301C-tree.png)

## TC and SC
- **TC = O(n*20):** at one bit each element is in only one group, so one level goes over at most n elements. There are 20 levels, one for each bit. That is about 4e6.
- 2 calls each time looks like 2^20 calls, but a group needs at least k elements to be called. So one level has at most n/k calls.
- **SC = O(n*20):** only one path of the recursion is in memory at a time.

## What went wrong
Before this, the idea was to sort and use a sliding window of size k. It fails on the 5th sample: 0 8 11 12 14 14 with k=4.
- the best window is 8 11 12 14, penalty 15-8 = 7
- the answer is 8 12 14 14, penalty 14-8 = 6

11 comes between 8 and 12 after sorting, but it is the only one of these with the last bit. **Close in value doesn't mean close in bits**, so the best k are not always together.

![sliding window, not working](../images/2301C-wrong-window.png)

## Suggestions
- pass the vector by reference (`vector<ll>&`). Without it every call copies the full vector
- `bits[i][indx]` is not needed, `(a[i]>>indx)&1` gives the bit directly. So keep the values in the vector and not the indexes
- a[i]<2^20, so the highest bit is 19

With these three: 38 MB in place of 84 MB on the biggest test, and about half the time.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/160408): same solution.

**Second way in it, without recursion:** keep a set of bits which are removed, empty at the start. From bit 19 to 0, try to add this bit to the set. It works if at least k numbers are the same in all the bits of the set, which is counted with a map of `a[i]&set`. If it works keep the bit, else leave it out. The answer is the sum of the bits which are left out. TC = O(n*20*log n).

<details><summary><b>Code</b> (your accepted code, debug and unused lines removed)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;

ll recur(vector<ll>si,vector<vector<bool>>&bits,ll indx,ll k){
    if(indx<0){
        return 0;
    }
    vector<ll>has,nothas;
    for(auto i:si){
        if(bits[i][indx]){
            has.push_back(i);
        }else{
            nothas.push_back(i);
        }
    }
    if((ll)has.size()<k && (ll)nothas.size()<k){
        return (1LL<<indx)+recur(si,bits,indx-1,k);
    }else if((ll)has.size()>=k && (ll)nothas.size()>=k){
        return min(recur(has,bits,indx-1,k),recur(nothas,bits,indx-1,k));
    }else if((ll)has.size()>=k){
        return recur(has,bits,indx-1,k);
    }else if((ll)nothas.size()>=k){
        return recur(nothas,bits,indx-1,k);
    }
    return 1e9;
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<ll>a,si;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
        si.push_back(i);
    }
    vector<vector<bool>>bits(n,vector<bool>(21,false));
    for(int i=0;i<n;i++){
        ll t=a[i],indx=0;
        while(t>0){
            if(t%2==1){
                bits[i][indx]=true;
            }
            t=t/2;
            indx++;
        }
    }
    ll ans=recur(si,bits,20,k);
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

<details><summary><b>Shorter code with the suggestions</b> (not submitted, same answers as yours on 20,000 random tests)</summary>

```cpp
ll recur(vector<ll>&a,ll indx,ll k){
    if(indx<0){
        return 0;
    }
    vector<ll>has,nothas;
    for(auto i:a){
        if((i>>indx)&1){
            has.push_back(i);
        }else{
            nothas.push_back(i);
        }
    }
    if((ll)has.size()<k && (ll)nothas.size()<k){
        return (1LL<<indx)+recur(a,indx-1,k);
    }
    ll ans=1e9;
    if((ll)has.size()>=k){
        ans=min(ans,recur(has,indx-1,k));
    }
    if((ll)nothas.size()>=k){
        ans=min(ans,recur(nothas,indx-1,k));
    }
    return ans;
}

void f(){
    ll n;cin>>n;
    ll k;cin>>k;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    cout<<recur(a,19,k)<<endl;
}
```
</details>
