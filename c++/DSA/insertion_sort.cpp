#include<bits/stdc++.h>
using namespace std;
void my_method();
void isort();
int main(){
    isort();
    return 0;
}
void my_method(){
    int n;
    cin >> n;
    int arr[n];
    for(int i=0;i<n;i++){
        cin >> arr[i];
    }
    for(int i=0;i<n;i++){
        for(int j=i;j>0;j--){
            if(arr[j]<arr[j-1]){
                int temp = arr[j];
                arr[j] = arr[j-1];
                arr[j-1] = temp;
                cout << "run\n";
            }
        }
    }
    for(int i=0;i<n;i++){
        cout << arr[i] << " ";
    }
}
void isort(){
    int n;
    cin >> n;
    int arr[n];
    for(int i = 0 ;i<n;i++){
        cin >> arr[i];
    }
    for(int i=n;i>=0;i--){
        for(int j=0;j<=n-i;j++){
            if(arr[j]>arr[j+1]){
                int temp;
                temp = arr[j];
                arr[j] = arr[j+1];
                arr[j+1] = temp;
            }
        }
    }
    for(int i = 0 ;i<n;i++){
        cout << arr[i] << " ";
    }
}