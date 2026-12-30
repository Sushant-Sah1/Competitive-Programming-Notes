# Game Theory: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Reach the losing position in one move](#reach-the-losing-position-in-one-move): Product Positive
- [Only what is shared by all can be saved](#only-what-is-shared-by-all-can-be-saved): diss_quack and Array Game
<!-- ideas:end -->

## Reach the losing position in one move
**Idea:** find a position where the one to move loses, then see if you can make it directly.

### Product Positive
- even number of -1: delete everything
- otherwise make the same number of 1s on both sides of one -1

[Open the question](../../../Questions/Product-Positive.md)

## Only what is shared by all can be saved
**Idea:** see what the other player can always break, and count only what he can't.

### diss_quack and Array Game
- one odd element is enough for Bob to stop the group halving, so only the common power of 2 saves moves

[Open the question](../../../Questions/2246D-Array-Game.md)
