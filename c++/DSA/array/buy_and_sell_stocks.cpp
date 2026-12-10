#include<bits/stdc++.h>
using namespace std;
int main(){
    int arr[] = {7, 1, 5, 3, 8, 4};
    int mini = arr[0], maxprofit = 0;
    for (int i = 0; i < 6;i++){
        int cost = arr[i]-mini;
        maxprofit = max(maxprofit, cost);
        mini = min(mini, arr[i]);
    }  
    cout << maxprofit;
    return 0;
}