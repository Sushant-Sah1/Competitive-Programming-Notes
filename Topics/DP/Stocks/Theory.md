# DP on Stocks

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Prices of a stock for each day. Buy and sell to get the max profit, holding at most one at a time. All the questions are the same dp with one small change.

There are many ways to buy and sell, so try all of them with dp.

## The two states
- **holding:** next we can only sell
- **not holding:** next we can only buy

Each day we either do it or skip the day.
- holding = max(was holding, was not holding - price)
- not holding = max(was not holding, was holding + price)

![the two states](../../../images/stock-states.png)

## Template
```cpp
int maxProfit(vector<int>& prices) {
    int n=prices.size();
    vector<int>cs(n+1,-1e9),cb(n+1,-1e9);
    // cb = holding, cs = not holding
    cs[0]=0;
    for(int i=1;i<=n;i++){
        cb[i]=max(cb[i-1],-prices[i-1]+cs[i-1]);
        cs[i]=max(cs[i-1],prices[i-1]+cb[i-1]);
    }
    return cs[n];
}
```

**Use case:** 7 1 5 3

| day | price | cb (holding) | cs (not holding) |
|---|---|---|---|
| 0 | | not possible | 0 |
| 1 | 7 | -7 | 0 |
| 2 | 1 | -1 | 0 |
| 3 | 5 | -1 | 4 |
| 4 | 3 | 1 | 4 |

Answer 4.

## What changes in each question

| Question | Change |
|---|---|
| [I: only once](../../../Questions/Stock-I.md) | just keep the least price before |
| [II: any number of times](../../../Questions/Stock-II.md) | the template |
| [III: at most 2](../../../Questions/Stock-III.md) | add "how many used" to the state |
| [IV: at most k](../../../Questions/Stock-IV.md) | one number for the next operation, even = buy, odd = sell |
| [Cooldown](../../../Questions/Stock-with-Cooldown.md) | buying uses the value from 2 days before |
| [Fee](../../../Questions/Stock-with-Fee.md) | subtract the fee once |

## Keep in mind
- holding at the start isn't possible, so it starts from a very small number and not 0
- count a transaction in only one place, at the buy or at the sell

## Ideas and their questions
<!-- ideas:start -->
- [Best buying day before this one](Questions.md#best-buying-day-before-this-one): Best Time to Buy and Sell Stock, Best Time to Buy and Sell Stock III
- [Holding or not holding](Questions.md#holding-or-not-holding): Best Time to Buy and Sell Stock II, Best Time to Buy and Sell Stock with Transaction Fee, Best Time to Buy and Sell Stock with Cooldown
- [Limited number of times](Questions.md#limited-number-of-times): Best Time to Buy and Sell Stock III, Best Time to Buy and Sell Stock IV
<!-- ideas:end -->
