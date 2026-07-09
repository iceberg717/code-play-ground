#include<bits/stdc++.h>
using namespace std;
int main(){
    int arr[5] = {3, 5, 6, 4, 9};
    sort(arr, arr + 5);
    for(int i : arr){
        cout << i << " ";
    }
    cout << endl;
    vector<int> v = {1, 2, 5, 6, 4};
    sort(v.begin(),v.end());
    for(auto i : v){
        cout << i << " ";
    }
    cout << endl;
    // for descending order
    sort(v.begin(), v.end(),greater<int>());
    for (auto i : v)
    {
        cout << i << " ";
    }
    return 0;
}