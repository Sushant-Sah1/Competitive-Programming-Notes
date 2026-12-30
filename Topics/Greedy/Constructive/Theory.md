# Constructive Algorithms

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The problem asks for an object which satisfies some conditions, and you give one example of it.

## How to think
1. **Solve the small ones by hand** (n=2, n=3). Can a bigger one be made by joining them? It works if the parts don't affect each other.
2. **Find a repeating pattern** which is always good in the middle. Problems can be only at the borders, and many questions allow a few.
3. **Think of non trivial cases and combinations**, like keeping all the multiples of the same number together.
4. **Join the pieces:** two dominos as a square is easier than one domino.
5. Look at the special element (degree 2, the odd one, the middle), and start from it.
6. **Can something already made be used to create something else?** Like joining two ready groups of children to make a bigger tree in [Tree Colorings](../../../Questions/2112E-Tree-Colorings.md).

## Check it
- a rough proof is enough. See if small mistakes pile up and break a big case.
- proofs are mostly by contradiction with the constraints or an observation
- or write a checker and run it for all the small cases

## Don't throw away an idea
Don't drop a logic until it is proven wrong. Be open to others, but if one is neither proven nor broken, think of it more. And if you can roughly see that something is wrong, leave it quickly.

## Ideas and their questions
<!-- ideas:start -->
- [Solve small blocks and join them](Questions.md#solve-small-blocks-and-join-them): Different Distances, Dominos are fun
- [A pattern which is always good in the middle](Questions.md#a-pattern-which-is-always-good-in-the-middle): Anisphia Wynn Palettia and Good Permutations
- [Don't lose an element for ever](Questions.md#dont-lose-an-element-for-ever): Longest Max Min Subsequence
- [Start from the special place](Questions.md#start-from-the-special-place): Reachability and Tree
- [Know what is surely safe](Questions.md#know-what-is-surely-safe): Catshock
<!-- ideas:end -->
