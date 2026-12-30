# Problem Solving Techniques

[Questions for this](Questions.md) | [Home](../../../README.md)

## Start from the end
Getting too many cases to handle from one side? **Try to solve from the other end.** Take the finished state and see what the operation does to it.

- the start can be anything, but the end has only one or two forms
- instead of the various ways to get the answer (the process), start from the end result

**Use case:** "remove peaks till there is none". The process has many ways. The end is always `\/`. So fix the bottom of it and count what has to go.

## Put the operations in one order
If two operations cancel each other or can be exchanged without changing the result, then assume a fixed order, like all deletes first. Then only the number of each one is left to try.

## Go only on the required ones
While iterating, sometimes we want to skip the things that won't give the answer. Make a special iteration only on the required ones.

## Try a simpler thing first
- replace something complicated ("the part between 2 peaks") with something simple (each element)
- solve it for a small n by hand, or print all the small cases with a brute force and look for the pattern

## Array and permutation questions
Most of them need one observation. After it, it is only implementation with prefix sum, stack, dp, set or priority queue. So spend the time on the observation.

## When you have an idea
- there is no need to prove everything fully. It should be enough to satisfy you and pass the tests.
- but don't throw away an idea before showing that it is wrong. Find one case where it fails.
- to check a greedy, take a small case like A>B>C and try another order

## Ideas and their questions
<!-- ideas:start -->
- [Start from the finished state](Questions.md#start-from-the-finished-state): Goods on the Shelf, Simons and Beating Peaks
- [Put the operations in one order](Questions.md#put-the-operations-in-one-order): Unstable Elements, Sakura Adachi and Optimal Sequences
- [Get close first, then fix the difference](Questions.md#get-close-first-then-fix-the-difference): Reachability and Tree
- [Don't repeat what is known](Questions.md#dont-repeat-what-is-known): Interactive Graph (Hard)
<!-- ideas:end -->
