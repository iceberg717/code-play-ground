#include<bits/stdc++.h>
using namespace std;
int main(){
    int arr[11] = {1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0},count=0,max=0;
    for (int i = 0; i < 11;i++){
        if(arr[i]==1){
            count++;
            if (max<count){
                max = count;
            }
        }
        else{
            count = 0;
        }
    }
    cout << max;
    return 0;
} 