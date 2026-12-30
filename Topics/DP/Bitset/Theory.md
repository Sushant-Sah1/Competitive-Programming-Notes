# Bitset

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
A bitset is a long row of bits, each one 0 or 1. Think of it as a `vector<bool>` of fixed size, with one big advantage: `|`, `&`, `^` and shift work on the **whole row at once**.

The computer stores 64 bits together in one word. So one operation on a bitset of size N takes about N/64 steps and not N.

## How to use it
```cpp
bitset<8>b;          // 8 bits, all 0
b[0]=1;              // turn on bit 0
b[3]=1;              // turn on bit 3
cout<<b<<endl;       // 00001001
cout<<b[3]<<endl;    // 1
cout<<b.count()<<endl;    // 2, number of bits which are on
cout<<(b<<2)<<endl;  // 00100100, every bit moves 2 places
cout<<(b|(b<<2))<<endl;   // 00101101, on in any of the two
```

**Indexing:** b[0] is the **rightmost** one when printed.
```
bitset<4>bs("1000");
bs[0]=0, bs[1]=0, bs[2]=0, bs[3]=1
```

**The size must be fixed in the code.** `bitset<k+1>` with k from input does not compile. Use the maximum constraint, like `bitset<200001>`.

**If a bit moves out of the row, it is just lost.** So sums bigger than the size are thrown away by themselves.

## Where it is used: fast subset sum
In [subset sum](../Subset-Sum/Theory.md), for each item v we did: dp[j] becomes true if dp[j-v] is true.

Think of dp as a row of bits. Bit j-v goes to place j, **for all j together**. That is just the full row shifted by v.
- `dp<<v`: all the sums when we take the item
- `dp`: all the sums when we don't take it
- so `dp|(dp<<v)` is both

![all sums move together](../../../images/bitset-shift.png)

So the complete inner loop becomes one line.

## Template
TC = O(n*C/64). (0 based indexing of i)
```cpp
bitset<200001>dp;
dp[0]=1;
for(int i=0;i<n;i++){
    dp=(dp|(dp<<v[i]));
}
// dp[C]==1 means sum C can be made
```

**Use case:** can we make 9 from 2 3 7? (using `bitset<13>`, all sums till 12)

| item | dp<<item | new dp | sums |
|---|---|---|---|
| start | | 0000000000001 | 0 |
| 2 | 0000000000100 | 0000000000101 | 0 2 |
| 3 | 0000000101000 | 0000000101101 | 0 2 3 5 |
| 7 | 1011010000000 | 1011010101101 | 0 2 3 5 7 9 10 12 |

dp[9]=1, so yes.

No need to worry about the direction of the loop here. `dp<<v` is made from the old dp, so each item is used once.

## How much it helps
n=2000 items and C=1e5: the normal way is 2e8 steps, bitset is about 3e6. This isn't a better algorithm, it is the same one with 64 times less work. But it is often just enough to pass the time limit.

## Keep in mind
- **only for possible or not.** It can't store max value or number of ways.
- it goes over the full size N always, even if C is small in this test. So with many tests check (tests)*(N/64) also.
- to get the best sum <=k, loop from 0 to k and keep the last j with dp[j]==1

## What to look for
- subset sum, and n*C is around 1e9 to 1e10, too slow normally but fine after dividing by 64
- a hard version of a question whose easy version is a normal subset sum

## Ideas and their questions
<!-- ideas:start -->
- [Subset sum in one line](Questions.md#subset-sum-in-one-line): Maple and Tree Beauty (Easy and Hard)
<!-- ideas:end -->
