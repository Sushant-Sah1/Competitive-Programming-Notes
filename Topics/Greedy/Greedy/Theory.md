# Greedy

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
At each step take the best choice for now, and never change it later. It works only if the best choice now never makes the rest worse.

## How to check a greedy
1. **Try another order on a small case.** Take 3 numbers A>B>C, do the operations in both orders and compare the results.
2. **Exchange:** take any other answer, change one choice to the greedy one, and see that it doesn't get worse.
3. **Compare the states:** if one state is never worse than another for everything that comes later, keep that one.
4. Find a counter example with a small brute force.

If the choice now affects later ones in both good and bad ways, greedy fails. Go for dp.

## Usual ideas
- **what is left matters:** only the last elements or the biggest one, not the full history
- **fix the answer** and write what must be true for it. If these conditions are also enough, just check them
- **take the earliest possible** if the later part has no condition
- **split by rank:** half small and half big, when each pair needs one of both

## Keep in mind
- no need to prove it fully, but it should pass the small cases tried by hand
- if the proof takes too long, write a brute force and compare

## Ideas and their questions
<!-- ideas:start -->
- [Keep the better state](Questions.md#keep-the-better-state): Grouping Increases, Valuable Cards
- [Try both orders on 3 numbers](Questions.md#try-both-orders-on-3-numbers): Duck Surplus
- [Small half with big half](Questions.md#small-half-with-big-half): Manhattan Pairs
- [Fix the answer and write the conditions](Questions.md#fix-the-answer-and-write-the-conditions): Cards Partition, Bridge Renovation
- [Take the earliest possible](Questions.md#take-the-earliest-possible): Predominant Frequency Division
<!-- ideas:end -->
