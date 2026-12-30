# Knapsack: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [One item has many options, pick only one](#one-item-has-many-options-pick-only-one): Color Rows and Columns
- [Infinite supply, stay on the same item](#infinite-supply-stay-on-the-same-item): Minimum Number of Coins, Rod Cutting
<!-- ideas:end -->

## One item has many options, pick only one
**Idea:** sometimes an item is not just take or not take. It gives a list of options (weight, value) and only one of them can be used. Read from the old dp and write in a copy, so that two options of the same item never mix.

### Color Rows and Columns
- item = one rectangle, options = get 1 point, 2 points, 3 points... each with its least cost
- weight = points, value = cost, and we need minimum cost for k points
- `cur=dp` first, then `cur[j+pa]=min(cur[j+pa],c+dp[j])` for each option

[Open the question](../../../Questions/2000F-Color-Rows-and-Columns.md)

## Infinite supply, stay on the same item
**Idea:** when an item can be used again, after taking it you stay on it: `dp[i][j-w]` and not `dp[i-1][j-w]`. In 1D the j loop goes up.

### Minimum Number of Coins
- item = coin, weight = its value, and each use costs 1
- minimum instead of maximum, so dp starts from a very big number and dp[0]=0

[Open the question](../../../Questions/Minimum-Number-of-Coins.md)

### Rod Cutting
- item = a piece of length i, weight = i, value = price[i]
- the same length can be cut many times, so complete knapsack with capacity n

[Open the question](../../../Questions/Rod-Cutting.md)
