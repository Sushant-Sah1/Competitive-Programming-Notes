# Subarray, Subsequence and Subset

[Home](../../../README.md)

## The difference
![subarray, subsequence and subset](../../../images/sub-types.png)

| | Side by side? | Order stays? | How many, for n elements |
|---|---|---|---|
| **subarray** (substring) | yes | yes | n*(n+1)/2 |
| **subsequence** | no | yes | 2^n |
| **subset** | no | not important | 2^n |

2^n includes the empty one. For n=4: 10 subarrays and 16 subsequences.

## Go through all of them (small n)
**All subarrays**, O(n^2). Keep the value while r moves, don't calculate it again.
```cpp
for(int l=0;l<n;l++){
    ll sum=0;
    for(int r=l;r<n;r++){
        sum+=a[r];           // sum of l to r
    }
}
```
**All subsequences**, O(n*2^n), only for n around 20. Each number is one [mask](../../Bitwise/Bitmasking/Theory.md): bit j on means a[j] is taken.
```cpp
for(ll i=0;i<(1LL<<n);i++){
    ll sum=0;
    for(int j=0;j<n;j++){
        if(((i>>j)&1)==1){
            sum+=a[j];
        }
    }
}
```

## Prefix sum
Sum of any subarray in O(1). pref[i] = sum of the first i elements, pref[0]=0.
```cpp
vector<ll>pref={0};
for(int i=0;i<n;i++){
    pref.push_back(pref[i]+a[i]);
}
// sum of l to r (1 based indexing)
ll ans=pref[r]-pref[l-1];
```
**Use case:** a = 5 7 2 4, pref = 0 5 12 14 18. Sum of 2 to 3 = pref[3]-pref[1] = 14-5 = 9 (7+2).

**Subarrays with sum k:** for each r we need an older prefix equal to pref[r]-k. Keep the count of the older ones in a map.

## What to try
**Subarray**
- sum or XOR of a range: prefix sum, [prefix XOR](../../Bitwise/XOR/Theory.md)
- 2 pointers or sliding window: only if making the window bigger moves the value in one direction, like the sum of positive numbers
- count or total over all of them: [4 ways](../Counting-Subarrays/Theory.md)
- best one ending at each index, or [divide and conquer](../../Problem-Solving/Divide-and-Conquer/Theory.md)

**Subsequence or subset**
- take or not take each element: recursion, then [dp](../../DP/Basics/Theory.md)
- the order matters: [Subsequences](../Subsequences/Theory.md), [LIS](../../DP/LIS/Theory.md)
- only the sum matters: [Subset Sum](../../DP/Subset-Sum/Theory.md)
