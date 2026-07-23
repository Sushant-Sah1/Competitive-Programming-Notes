# ninja training [https://www.geeksforgeeks.org/problems/geeks-training/1]


- here we use dp[i][j] {i->0 to n-1 and j-> 0 to 2} i represent current day [indx] and j represent training mode.
- dp[i][j] states including ith day jth training what is the maixmum merit points. 
- translation dp[i][j]=a[i][j]+max(dp[i-1][ of all k such that k!=j])

> this a another type of dp where we just include cur to one of the previously found state.
> as per standard techinque in subarray/subsequence dp where we either include or start new , we only include as starting new reduces the maximum sum as we r not including elements that could contribute as well as cuz all the rest of the elements are only +ve

     
```cpp  
//RECURSIVE
int g(int tt,int i,vector<vector<int>>&v){
    if(i==-1){
        return 0;
    }
    int m=0;
    if(tt!=0){
        m=max(v[i][0]+f(0,i-1,v,dp),m);
    }
    if(tt!=1){
        m=max(v[i][1]+f(1,i-1,v,dp),m);
    }
    if(tt!=2){
        m=max(v[i][2]+f(2,i-1,v,dp),m);
    }
    return m;
}

//MEMIOSATION
int f(int tt,int i,vector<vector<int>>&v,vector<vector<int>>&dp){
    if(i==-1){
        return 0;
    }
    if(i<dp.size()){
        if(dp[i][tt]!=-1){
            return dp[i][tt];
        }
    }
    int m=0;
    if(tt!=0){
        m=max(v[i][0]+f(0,i-1,v,dp),m);
    }
    if(tt!=1){
        m=max(v[i][1]+f(1,i-1,v,dp),m);
    }
    if(tt!=2){
        m=max(v[i][2]+f(2,i-1,v,dp),m);
    }
    if(i<dp.size()){
        dp[i][tt]=m;
    }
    
    return m;
}


int ninjaTraining(int n, vector<vector<int>> &points)
{
    // vector<vector<int>>dp(n-1,vector<int>(3,-1));
    // return f(-1,n-1,points,dp);

    // TABULATION
    // vector<vector<int>>dp(n,vector<int>(3,-1));
    // dp[0][0]=points[0][0];
    // dp[0][1]=points[0][1];
    // dp[0][2]=points[0][2];
    // for(int i=1;i<n;i++){
    //     dp[i][0]=points[i][0]+max(dp[i-1][1],dp[i-1][2]);
    //     dp[i][1]=points[i][1]+max(dp[i-1][0],dp[i-1][2]);
    //     dp[i][2]=points[i][2]+max(dp[i-1][1],dp[i-1][0]);
    // }
    // return max(dp[n-1][0],max(dp[n-1][1],dp[n-1][2]));

    // SPACE OPTIMIZATION
    int pa=points[0][0];
    int pb=points[0][1];
    int pc=points[0][2];
    int a,b,c;
    for(int i=1;i<n;i++){
        a=points[i][0]+max(pb,pc);
        b=points[i][1]+max(pa,pc);
        c=points[i][2]+max(pb,pa);
        pa=a;
        pb=b;
        pc=c;
    }
    return max(pa,max(pb,pc));
}
```