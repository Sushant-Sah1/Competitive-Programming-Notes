# COUNTING TYPE QUESTIONS IN SUBARRAYS

### #1 enumerate the subarrays (fix one endpoint, count the valid other endpoint).
> for each i count number of subarrays originating from any point in its left (or itself)  [used for number of arrays] [can also be used to count contributions for each subarray]
- either remove the unwanted subarrays (count of subarrays) starting from 0 and ending at some other point on left of or equal to i (usually used) 
- add subaarays ending at i-1 (count of subarrays), orginitaing from any point on left of it 

### #2 enumerate the contributions (fix an element/role, count the subarrays it lives in).
> particular set of elements satisfying a given condition , then count number of saubaarys they are in . [used to count the total value of all subarrays ]
-  main thing here is to get the left pointer and right pointer till where this given element is valid.

### #3 Complementary counting / inclusion–exclusion.
> When the bad subarrays[SUBARRAYS WHICH ARE NOT SATISFYING THE CONDITION] are easier to describe than the good ones

### #4 Divide & conquer (count subarrays entirely-in-left + entirely-in-right + crossing the split). This is a structurally different enumeration.







## Total Matching Pairs [https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/DI][inferos group placement and internship 2026 contest]  [#2]
- standard technique of problem solving . instead of trying to find score for each subarray , count in how many windows a given pair comes. 
>[THIS IS PRETTY SIMILAR TO FINDING EXPECTATION VALUE IN SOME QUESTIONS {GIVEN X MEN AND Y WOMEN STIING IN (X+Y) CHAIRS LINED TOGETHER , WHAT IS THE EXPECTATION VALUE OF THE NUMBER PAIRS SITTING TOGETHER .=> HERE FOR EACH PAIR FIND EXPECTATION OF TIMES A PAIR OF OPPOSITE GENDER WILL SIT ON IT . BY LINEARITY OF EXPECTATION VALUE WE FIND THE EXPECTATION OF NUMBER OPPOSITE GENDERS SITTING SIDE BY SIDE AS SUM OF EXPECTATION OF EACH ADJACENT SEATS}]
- now the for counting the number of windows this pair will be present is use this concept ->
[st,....i,....,j....,end]; lets number of elements from [st,i] be x and from [j,end] be y , then number of windows having i and j inside then is x*y.
- now if we go by naive way , we get tc n^2 ... we cant do it...
- SO finally to convert it to n , we will use map . at each i ans+=count(i to end)*mp[a[i]],in map[a[i]] add (i+1)-> number ofelements from st to ith indx .
- why ? => lets i , j be same as k . ans= [st,i]*[k,end]+[st,j]*[k,end]=> ([st,i]+[st,j])*[k,end] . now for next same a[idx] . we will also place [st,k] in map so we could directly mutliple.
```cpp
void f(){
    long long n;cin>>n;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    map<ll,ll>mp;
    ll ans=0;
    for(int i=0;i<n;i++){
        ans+=(mp[a[i]]*(n-i));
        mp[a[i]]+=(i+1);
    }
    cout<<ans<<endl;
}
```


## Fullmetal Bitchemist [https://codeforces.com/contest/2237/problem/D]  [#1]
- 


## Exquisite Array [https://codeforces.com/problemset/problem/2184/E]  [#2]
- here note that is k1>k2 , then all the subarrays in k1 must be included in k2.
- using #1 is messy. using #2 is much better 
- so just find arrays with minimum dif==k , then use suffix sum.
- for given k=k1, difference d<k1 is invalid , hence what we can do is mark all the indexes with difference less than k1 and that will act as boundary.
- sequential compute for difference in increasing order and mark the boundaries. 
