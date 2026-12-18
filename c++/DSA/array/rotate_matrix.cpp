#include<bits/stdc++.h>
using namespace std;
int main(){
    int n = 3,x=0,y=0,z=0;
    int arr[3][3] = {1, 2, 3, 4, 5, 6, 7, 8, 9};
    int r1[3], r2[3], r3[3];
    for (int i = 0; i < n;i++){
        for (int j = 0; j < n;j++){
            if(i==0){
                r1[j] = arr[i][j];
            }
            else if(i==1){
                r2[j] = arr[i][j];
            }
            else{
                r3[j] = arr[i][j];
            }
        }
    }
    for (int i = 0; i < n;i++){
        for (int j = 0; j < n;j++){
            if(j==0){
                arr[i][j] = r3[i];
            }
            else if(j==1){
                arr[i][j] = r2[i];
            }
            else{
                arr[i][j] = r1[i];
            }
        }
    }
    for (int i = 0; i < n;i++){
        
        for (int j = 0; j < n;j++){
            cout << arr[i][j] << " ";
        }
        cout << "\n";
    }
        return 0;
}