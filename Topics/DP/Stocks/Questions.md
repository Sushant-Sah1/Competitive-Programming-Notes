# DP on Stocks: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Best buying day before this one](#best-buying-day-before-this-one): Best Time to Buy and Sell Stock, Best Time to Buy and Sell Stock III
- [Holding or not holding](#holding-or-not-holding): Best Time to Buy and Sell Stock II, Best Time to Buy and Sell Stock with Transaction Fee, Best Time to Buy and Sell Stock with Cooldown
- [Limited number of times](#limited-number-of-times): Best Time to Buy and Sell Stock III, Best Time to Buy and Sell Stock IV
<!-- ideas:end -->

## Best buying day before this one
**Idea:** fix the selling day, and keep the least price before it.

### Best Time to Buy and Sell Stock
- ans = max of price - least price before

[Open the question](../../../Questions/Stock-I.md)

### Best Time to Buy and Sell Stock III
- one transaction in the left part and one in the right part, for every cut

[Open the question](../../../Questions/Stock-III.md)

## Holding or not holding
**Idea:** what we can do today depends only on if we have a stock. So these are the two states.

### Best Time to Buy and Sell Stock II
- the base question, no limit
- greedy also works: take every increasing part

[Open the question](../../../Questions/Stock-II.md)

### Best Time to Buy and Sell Stock with Transaction Fee
- subtract the fee when buying

[Open the question](../../../Questions/Stock-with-Fee.md)

### Best Time to Buy and Sell Stock with Cooldown
- buy from the "not holding" of 2 days before

[Open the question](../../../Questions/Stock-with-Cooldown.md)

## Limited number of times
**Idea:** add the number of transactions to the state.

### Best Time to Buy and Sell Stock III
- dp[day][used][holding or not]

[Open the question](../../../Questions/Stock-III.md)

### Best Time to Buy and Sell Stock IV
- buy and sell always alternate, so one number (next operation) is enough

[Open the question](../../../Questions/Stock-IV.md)
