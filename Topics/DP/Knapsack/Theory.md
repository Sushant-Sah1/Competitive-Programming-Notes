# Knapsack

[Questions for this](Questions.md) | [Home](../../../README.md)

## The question
You have n items. Item i has weight w[i] and value v[i]. The bag can hold at most W weight. Find the maximum total value.

We can't try every group of items, it is 2^n. But we only care about **how much weight is used**, not about which items were taken. So store the best answer for every weight.

## Thinking of the dp
For each item there are only two choices:

![take or not take](../../../images/knapsack-1.png)

- **not take:** best of the previous items with the same capacity
- **take:** v[i] + best of the previous items with capacity j-w[i]

dp[i][j] = best value using the first i items with capacity j
```
dp[i][j] = max( dp[i-1][j] , v[i]+dp[i-1][j-w[i]] )
```
With no items or no capacity the value is 0.

## Removing one dimension
Row i only needs row i-1. So keep one array dp[j], and update it item by item. **Only the direction of the j loop decides how many times an item can be used:**

- j from **W down to w[i]**: dp[j-w[i]] is not updated yet, so it is without this item. Item used **once**.
- j from **w[i] up to W**: dp[j-w[i]] is already updated, it may already have this item. Item used **again and again**.

## Type 1: 0/1 knapsack
Each item only once. TC = O(n*W), SC = O(W). (1 based indexing of i)
```cpp
vector<ll>dp(W+1,0);
for(int i=1;i<=n;i++){
    for(int j=W;j>=w[i];j--){
        dp[j]=max(dp[j],dp[j-w[i]]+v[i]);
    }
}
```

**Use case:** W=4, items (w,v) = (1,15) (3,20) (4,30)

| after item | dp[0] | dp[1] | dp[2] | dp[3] | dp[4] |
|---|---|---|---|---|---|
| start | 0 | 0 | 0 | 0 | 0 |
| (1,15) | 0 | 15 | 15 | 15 | 15 |
| (3,20) | 0 | 15 | 15 | 20 | 35 |
| (4,30) | 0 | 15 | 15 | 20 | 35 |

Answer 35, first and second item. (15+20)

## Type 2: Complete knapsack
Each item as many times as you want (infinite supply). TC = O(n*W). (1 based indexing of i)
```cpp
vector<ll>dp(W+1,0);
for(int i=1;i<=n;i++){
    for(int j=w[i];j<=W;j++){
        dp[j]=max(dp[j],dp[j-w[i]]+v[i]);
    }
}
```
**Use case:** same items. Now the first item can be taken 4 times, so the answer is 60.

In the 2D way, "take" stays on the same item: `dp[i][j-w[i]]` and not `dp[i-1][j-w[i]]`.

## Type 3: Multiple knapsack
Item i can be taken at most freq[i] times.

Easy way: put each item freq[i] times and do 0/1 knapsack. TC = O(W*(sum of freq)).
```cpp
vector<ll>dp(W+1,0);
for(ll i=0;i<n;i++){
    ll cnt=freq[i];
    for(ll rep=0;rep<cnt;rep++){
        for(ll j=W;j>=w[i];j--){
            dp[j]=max(dp[j],dp[j-w[i]]+v[i]);
        }
    }
}
```

**Better way:** split freq into powers of 2 and the remainder. 13 = 1,2,4,6. Any count from 0 to 13 is a sum of some of these, so 4 items do the work of 13. TC = O(W*(sum of log(freq))). (0 based indexing of i)
```cpp
vector<ll>dp(W+1,0);
for(ll i=0;i<n;i++){
    ll cnt=freq[i];
    for(ll b=1;cnt>0;b*=2){
        ll take=min(b,cnt);
        ll c=w[i]*take;
        ll val=v[i]*take;
        for(ll j=W;j>=c;j--){
            dp[j]=max(dp[j],dp[j-c]+val);
        }
        cnt-=take;
    }
}
```
**Use case:** item (w=4, v=3) with freq 13 becomes (4,3) (8,6) (16,12) (24,18), and each one is taken once or not at all.

## Changing it for other questions
| Question asks | dp stores | start |
|---|---|---|
| max value, weight at most W | max | all 0 |
| min cost, weight **exactly** j | min | dp[0]=0, others very big (not possible yet) |
| least number of items to make j (coin change) | min, with value 1 for each item | dp[0]=0, others very big |
| most number of items to make j | max, with value 1 for each item | dp[0]=0, others very small |
| can we make sum j | true/false | dp[0]=true, see [Subset Sum](../Subset-Sum/Theory.md) |
| how many ways to make j | sum of ways | dp[0]=1, see [Counting](../Counting/Theory.md) |

There might be other constraints also (multidimension knapsack), like picking exactly k elements with total sum t. Then add one more dimension for it.

## What to look for
- pick some items, and there is a limit or a target on their total
- greedy fails, as taking the best looking item first can block a better group
- the limit is small enough for an array (n*W around 1e8). In a question, look for which number is small, that one is the "weight".
- weight and value may have other names: points and cost, length and price

## Ideas and their questions
<!-- ideas:start -->
- [One item has many options, pick only one](Questions.md#one-item-has-many-options-pick-only-one): Color Rows and Columns
- [Infinite supply, stay on the same item](Questions.md#infinite-supply-stay-on-the-same-item): Minimum Number of Coins, Rod Cutting
<!-- ideas:end -->
