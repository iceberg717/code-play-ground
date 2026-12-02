#include<bits/stdc++.h>
using namespace std;
int bsort();
int main(){
    // int n;
    // cin >> n;
    // int arr[n];
    // for (int i=0;i<=n-2;i++) cin >> arr[i];
    // for(int i=0;i<n;i++){
    //     int min = i;
    //     for(int j=i;j<=n-1;j++){
    //         if(arr[j]<arr[min]) min = j;
    //     }
    //     int temp = arr[i];
    //     arr[i] = arr[min];
    //     arr[min] = temp;
    // }
    // for (int i=0;i<n;i++){
    //     cout << arr[i] << " ";
    // }
    bsort();
    return 0;
}
int bsort(){
    int n;
    cin >> n;
    int arr[n];
    for(int i=0;i<n;i++){
        cin >> arr[i];
    }
    for(int i=0;i<n;i++){
        int max = i;
        for(int j = i+1;j<n;j++){
            if(arr[max]>arr[j]) max=j;
        }
        
            int temp;
            temp = arr[i];
            arr[i] = arr[max];
            arr[max] = temp;
        
    }
      for(int i=0;i<n;i++){
        cout << arr[i] << " ";
    }
}