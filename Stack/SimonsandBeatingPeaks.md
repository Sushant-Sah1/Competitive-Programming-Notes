# Simons and Beating Peaks [https://codeforces.com/problemset/problem/2205/D]
- note for a[i]>[i-1] && a[i]>a[i+1] . we can REMOVE EITHER a[i-1] or a[i+1]    NOT a[i]
- final configs can be / or \ or \/ .
- observe there can be 2 valleys.
- observe to get these we need to remove multiples from right or left. or both.
- HOW DO WE REMOVE ???  to remove we remove either all element less than given on left or on right , or number greater than given from right or left
- NOW OBSERVE \/ , PEAKS ON ITS LEFT WILL ALWAYS REMOVE ELEMENTS LESS THAN GIVEN ON ITS LEFT  AND PEAKS ON RIGHT WILL ALWAYS REMOVE LEEMENT ON ITS RIGHT LESS THAN THE GIVEN ELEMENT.
- SO WE CAN FOR EACH BETWEEN 2 PEAKS FIND THE SUM REMOVED FROM LEFT AND REMOVED FROM RIGHT TO GET ANSWER [BEACUSE ONLY 1 VALLEY WILL REMAIN AT THE END]
> BUT INSTEAD OF BETWEEN 2 PEAKS , NOTE 1 ELEMENT WILL ALWAYS BE THE VALLEY IN THESE PEAKS , SO WHY NOT DO IT FOR EACH ELEMENT , CONSIERING IT TO BE FINAL VALLEY
- SO FOR ELEMENTS TO REMOVE ELEMENTS FROM RIGHT OR LEFT USING STACKS


> WE NEED TO REMOVE ALL ELEMENTS ON LEFT [ADJANCENT TO CURRENT ELEMENT] LESS THAN ITS VALUE , ULTIMATELY GET TO ELEMENT CLOSEST AND JUST GREATER.
>IF NEW ELEMENT ADD IS GREATER THAN PREVIOUS WILL ALWAYS BE REQUIRED TO BE CHOSEN FOR ELEMENTS EVEN LESS THAN ITS PREVIOUS EL;EMENT AS IT IS CLOSER TO THEM [FOR ELEMENT THAT WILL BE ON RIGHT OBVIOUSLY]
>SO JUST DIRECTLY POP OUT ALL LEEMENT SON LEFT LESS THAN CURRENT

- also not doing this will  give use count on elements in the final array includeing this element , substracting from toal elements travelled gives elements removed.






> NOTE INSTEAD ON VARIOUS WAYS TO GET ANSWER [PROCESS] , STARTING FROM END RESULTS MAKES IT MORE CLEAR

> INSTEAD OF TAKING THE CASE OF SOMETHING MORE COMPLICATED "BETWEEN 2 PEAKS" , WHY NOT JUST USE EACH ELEMENT , NOTING WE ULTIMATELY PRESERVE A VALLEY AND ONE OF THE ELEMENT WILL BE THIS VALLEY


```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

/*
   READ THE QUESTION PROPERLY DONT RUSH,
   U R NOT INTELLIGENT ENOUGH TO GRASP THE WHOLE QUESTION IN ONE GO


   IF U R RUSHING U WILL GET WRONG QUESTION REQUIREMENT 
   AND WILL 100% GET IT WRONG, OR WONT BE ABLE TO SOLVE IT
       ->READ THE QUESTION ATLEAST 2 TIMES BEFORE STARTING TO SOLVE 
*/

/*
   got stuck while solving after reading the question ? 
       => RE-READ THE QUESTION 
*/


/*
   THERE IS NO NEED TO FULLY PROVE UR APPROACH IN LOT OF PROBLEMS , JUST ENOUGH THAT IT PASSES STRESS TEST AND SATISFY U
*/

/*
   MAKE SURE TO CONFIRM UR OBSERVATION/LOGIC AGAINST THE QUESTION 
*/
 
/*
   WRITE OBSERVATIONS/FLOW OF LOGIC HERE  


*/


/*
   WHAT WENT WRONG IN CONTEST 
       
*/


void f(){
    long long n;cin>>n;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<ll>prev(n,-1),next(n,-1);
    stack<ll>st;
    for(int i=0;i<n;i++){
        while(!st.empty()){
            if(st.top()<a[i]){
                st.pop();
            }else{
                break;
            }
        }
        prev[i]=(i-(ll)st.size());
        st.push(a[i]);
    }
    // for(auto i:prev){
    //     cout<<i<<' ';
    // }
    // cout<<endl;
    while(!st.empty()){
        st.pop();
    }
    for(int i=n-1;i>=0;i--){
        while(!st.empty()){
            if(st.top()<a[i]){
                st.pop();
            }else{
                break;
            }
        }
        next[i]=((n-1-i)-(ll)st.size());
        st.push(a[i]);
    }
    // for(auto i:prev){
    //     cout<<i<<' ';
    // }
    // cout<<endl;
    ll ans=n;
    for(int i=0;i<n;i++){
        ans=min(ans,prev[i]+next[i]);
    }
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/input.txt", "r", stdin);
       freopen("C:/Users/susha/Desktop/VSCODEFOLDER/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f();
    }
}
```