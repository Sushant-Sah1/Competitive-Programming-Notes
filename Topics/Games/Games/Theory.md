# Game Theory

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Two players play turn by turn, both play the best. The one who can't move loses (usually).

- **losing position:** every move from it goes to a winning position (or there is no move)
- **winning position:** at least one move goes to a losing position

## How to think
1. Find the smallest losing positions by hand: no element, one element, two elements.
2. **Try to create a losing position for the other player in the first one or two moves.** Many games end directly like this.
3. **Copy strategy:** if the position is the same on both sides, whatever the other one does on one side, do the same on the other side. The one who starts loses.
4. What never changes, or changes by exactly 1 every move? Then only odd or even matters.

**Use case:** 1 1 -1 1 1, remove a subarray with product 1. Same number of 1s on both sides. If one player removes a 1 on the left, the other removes a 1 on the right. At the end only -1 is left, and the first player has no move.

![copy the move on the other side](../../../images/mirror.png)

## Ideas and their questions
<!-- ideas:start -->
- [Reach the losing position in one move](Questions.md#reach-the-losing-position-in-one-move): Product Positive
- [Only what is shared by all can be saved](Questions.md#only-what-is-shared-by-all-can-be-saved): diss_quack and Array Game
<!-- ideas:end -->
