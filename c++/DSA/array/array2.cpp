#include<bits/stdc++.h>
using namespace std;
int main(){
    int arr[7] = {1, 0, 3, 0, 5, 0, 7},temp;
    for (int i = 0; i < 6;i++){
        for(int j = i; j < 6;j++){
            if(arr[j]==0){
                temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }
    for (int i = 0; i < 7; i++)
    {
        cout << arr[i] << " ";
    }
        return 0;
}