# XOR

[Questions for this](Questions.md) | [Home](../../../README.md)

New to bits? Read [Bitwise Basics](../Basics/Theory.md) first.

## What it does
A bit of `a^b` is on if the two bits are **different**.

```
a   = 1100 (12)
b   = 1010 (10)
a^b = 0110 (6)
```

## What you get from it
**1. Same numbers cancel.** `x^x=0` and `x^0=x`. The order does not matter.
- x taken even times gives 0
- x taken odd times gives x, eg `x^x^x=x`

**2. A bit of the total XOR is on only if odd number of elements have it.** So to make XOR maximum, we want the higher bits to have odd count.

**3. XOR can be undone.** If `a^b=c` then `a=b^c` and `b=a^c`. Because XOR by the same number again removes it.

**4. Even number and its next odd:** `e^(e+1)=1`, as only the last bit is different. Eg 6^7 = 110^111 = 1. This gives the [XOR from 0 to n](../XOR-0-to-n/Theory.md) pattern.

## Template: prefix XOR
XOR of any subarray in O(1), just like prefix sum. Instead of subtracting, XOR again.

pref[i] = XOR of the first i elements, pref[0]=0.
```cpp
vector<ll>pref={0};
for(int i=0;i<n;i++){
    pref.push_back(pref[i]^a[i]);
}
// xor of l to r (1 based indexing)
ll ans=pref[r]^pref[l-1];
```

**Use case:** a = 5 1 4 1
- pref = 0 5 4 0 1
- XOR of 2 to 4 = pref[4]^pref[1] = 1^5 = 4, and 1^4^1 = 4
- pref[0]==pref[3], so XOR of 1 to 3 is 0 (5^1^4=0)

So **a subarray has XOR 0 when two prefix XORs are equal**.

Going back from prefix XOR to the array: `a[i]=pref[i]^pref[i-1]`.

## What to look for
- "comes twice", "comes even times": XOR everything
- "subarray with XOR 0 (or k)": use prefix XOR, and think of how many times each value comes
- many parts having the same XOR: join them, 3 parts are the same as 1 part
- remove something from a total XOR: XOR it one more time

## Ideas and their questions
<!-- ideas:start -->
- [Same numbers cancel](Questions.md#same-numbers-cancel): Unique Numbers (1 and 2)
- [Join parts which have the same XOR](Questions.md#join-parts-which-have-the-same-xor): Nimish and Partitioning
- [Work on the prefix XOR, not on the array](Questions.md#work-on-the-prefix-xor-not-on-the-array): XOR Problem
<!-- ideas:end -->
