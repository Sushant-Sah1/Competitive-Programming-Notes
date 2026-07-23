# for recursion

- in grid type questions when we can only go r, d only then to get recur(i,j)=operation(recur(i-1,j),recur(i,j-1)) . because it is confirmed we will always land of place we havent come by

- but when we can go u, d, l, r then we can have to make sure we dont go anywhere we already came by , it will be helpful to keep a visted array , just like graphs.


> also note that instead for going 0,0 to n,m ; we can go n,m to 0,0 .it might be easier.