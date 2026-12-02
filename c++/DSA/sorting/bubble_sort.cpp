#include<bits/stdc++.h>
using namespace std;
void best_method();
int main(){
    best_method();
    return 0;
} 
void best_method(){
    int n;
    cin >> n;
    int arr[n];

    // Input array
    for (int i = 0; i < n; i++) {
        cin >> arr[i];
    }

    // Bubble Sort (reverse outer loop + early stop)
    for (int j = n - 1; j > 0; j--) {
        int swapped = 0; // reset for each pass

        for (int i = 0; i < j; i++) {
            if (arr[i] > arr[i + 1]) {
                // swap using temp variable
                int temp = arr[i];
                arr[i] = arr[i + 1];
                arr[i + 1] = temp;

                swapped = 1;
            }
        }

        // if no swaps occurred, array is already sorted → stop early
        cout << "run\n";
        if (swapped == 0)
            break;
    }

    // Output sorted array
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
}
void my_method(){
    int n;
    cin >> n;
    int arr[n];
    for (int i=0;i<n;i++){
        cin >> arr[i];
    }
    for (int j=0;j<n-1;j++){
        for(int i=0;i<j;i++){
            if(arr[i]>arr[i+1]){
                int temp = arr[i];
                arr[i] = arr[i+1];
                arr[i+1] = temp;
        }
    }
    }
    for (int i=0;i<n;i++){
        cout << arr[i] << " ";
    }
}
