#include<bits/stdc++.h>
using namespace std;
void selection_sort(int arr[],int n);
void bubble_sort(int arr[],int n);
void insertion_sort(int arr[],int n);
int main(){
    int n;
    cin>>n;
    int arr[n];
    for(int i=0;i<n;i++){
        cin >> arr[i];
    }
    bubble_sort(arr,n);
    for(int i=0;i<n;i++){
        cout << arr[i] << " ";
    }
    return 0;
}
void selection_sort(int arr[],int n){
    int temp;
    for(int i=0;i<n-1;i++){
        int min=i;
        for(int j=i;j<n;j++){
            if(arr[min]>arr[j]){
                min = j;
            }
        }
        temp = arr[i];
        arr[i] = arr[min];
        arr[min] = temp;
    }
}
void bubble_sort(int arr[],int n){
    int temp;
    for(int i=n-1;i>0;i--){
        int swap=0;
        for(int j=0;j<i;j++){
            if(arr[j]>arr[j+1]){
                temp = arr[j];
                arr[j] = arr[j+1];
                arr[j+1] = temp;
                swap+=1;
            }
            if(swap==0){
                break;
            }
        }
    }
}
void insertion_sort(int arr[],int n){

}