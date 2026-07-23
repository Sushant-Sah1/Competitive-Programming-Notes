> WE USUALLY USE DO WHEN WE CAN FIND ANSWER OF CURRECT STATE USING PREVIOUSLY FOUND STATES ONLY AND STORE THE STATES.


> a generic use case of dp is when there are to many cases, but with some operations or observation boil down these cases , into few iteratable cases ,                                                                                 example =>  for divisble by 3 , we can use mod , so boil down all the cases 0,1,2,3,4,5,6,7,8,9... to 0,1,2            like->
###### Abhinav's Lost Array [https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/G]
- easy to see we only care about the raimder of k with 3 where k belongs to [l,r], count the number of elements with remainders 0,1,2 and use then in counting.

->THINKING ABOUT COMBINATORICS SOLTUION WITH LOOPS (THAT IS TRYING LETS SAY X ELEMENTS TO BE TRIPLETS AND Y LETS TO BE DOUBLES AND Z BE SINGLES . THEN I WAS THINKING OF HOW TO COUNT THEM FOR EACH LENGHT AND THEN HOW TO INCLUDE PERMUATION => GETTING WAY TO COMPLEX COULDNT DO IT)

=> SOLUTION WAY (MUCH BETTER):-
    USE DP:-
    - dp state till i indx , number of distinct permuations such that remainder is j {j vary from 0 to 2}.
    - FOR EACH J OF I DP[I][J] USE-> if using remainder 0 -> DP[I-1][j]
                                        if using remainder 1 -> DP[I-1][J-1]
                                        if using remainder 2 -> DP[I-1][J-2]
                                            NOT FOR EACH EXACT TRANSITION IS ->
                                                DP[I][J]+=DP[I-1][(J-remainder+3)%3]*(number of elements having this remainder)
- note that this method of dp directly calculates distinct permuations.so no need to exclusively multiply something to get permuation eg for i=1, calculates reminader 1 first separately and 2 remainder separately and i-2 , for remaidner 2 , prev remainder 1 is included and for remainder 1 , prev reminader 2 is include => handles permuation =>[1]->[1,2] ; [2]->[2,1]

> why dp ? => if we can get all distinct permuations for arr till i-1 having raminder (J-remainder+3)%3 , we can get distinct permuations for arr till i having remainder j.
