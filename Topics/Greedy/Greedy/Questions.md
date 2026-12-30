# Greedy: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Keep the better state](#keep-the-better-state): Grouping Increases, Valuable Cards
- [Try both orders on 3 numbers](#try-both-orders-on-3-numbers): Duck Surplus
- [Small half with big half](#small-half-with-big-half): Manhattan Pairs
- [Fix the answer and write the conditions](#fix-the-answer-and-write-the-conditions): Cards Partition, Bridge Renovation
- [Take the earliest possible](#take-the-earliest-possible): Predominant Frequency Division
<!-- ideas:end -->

## Keep the better state
**Idea:** compare what is left after each choice. If one state is never worse for the future, take it.

### Grouping Increases
- only the last elements of the two groups matter, and a bigger one is never worse

[Open the question](../../../Questions/1919C-Grouping-Increases.md)

### Valuable Cards
- make each segment as long as possible, the next one can only gain

[Open the question](../../../Questions/1992F-Valuable-Cards.md)

## Try both orders on 3 numbers
**Idea:** take A>B>C and do the operations in both orders. The result shows which one is better.

### Duck Surplus
- left first gives x+y+z, right first gives x+y+2z, so go from left to right

[Open the question](../../../Questions/2237C-Duck-Surplus.md)

## Small half with big half
**Idea:** to maximise a sum of differences, each pair should have one from the small half and one from the big half. Split by rank, so both halves have the same size.

### Manhattan Pairs
- do it for x and y together: pair the opposite quarters

[Open the question](../../../Questions/2122C-Manhattan-Pairs.md)

## Fix the answer and write the conditions
**Idea:** assume that the answer is s. Write what is needed for it, and check if that is enough.

### Cards Partition
- decks >= max count, and the total must be a multiple of s which can be reached

[Open the question](../../../Questions/2018A-Cards-Partition.md)

### Bridge Renovation
- use the cuts with the least waste, the 18s which are left go three per plank

[Open the question](../../../Questions/2038L-Bridge-Renovation.md)

## Take the earliest possible
**Idea:** finish the current thing as early as possible, so that the most is left for the others.

### Predominant Frequency Division
- shortest first part, then shortest second part

[Open the question](../../../Questions/2242B-Predominant-Frequency-Division.md)
