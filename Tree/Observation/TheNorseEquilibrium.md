## The Norse Equilibrium [https://codeforces.com/gym/663466/problem/C]
- consider a particular state of question marks 
- let there be x ones and (n-x) zeros.
- consider a subtree [there will be an edge connectiong it to the main tree]
    let it have y ones and s nodes, so zeros (s-y)

    then main tree have (n-s)nodes and (x-y) ones and (n-s-x+y) zeros

- trying out the required condition:>
    (s-y)=(x-y)
    =>  s==x for this edge to be Equilibrated .

    hence nodes in subtree must be equal to total number of ones.

#### solution =>
- for each node [root of subtree , for the edge connecting it to main subtree], calculate the number of nodes in this subtree and add 1 representing this count .
- count total ones before assinging , also count total ? .
- starting from this total ones to total ones + total ? find the maximum value [number of subtree having a particular number of nodes] . THIS WILL BE THE ANSWER

> VERY VERY SIMILAR TO COIN FLIPPING PUZZLE .