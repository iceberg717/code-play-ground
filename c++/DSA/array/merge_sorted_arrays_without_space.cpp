#include<bits/stdc++.h>
using namespace std;
int main(){
    vector<int> nums1 = {1, 3, 5, 7};
    int n = nums1.size();
    vector<int> nums2 = {0, 2, 6, 8, 9};
    int m = nums2.size();
    int left = n - 1, right = 0;
    while(left>=0 && right<m){
        if(nums1[left]>nums2[right]){
            swap(nums1[left], nums2[right]);
            left--, right++;
        }
    }
    sort(nums1.begin(), nums1.end());
    sort(nums2.begin(), nums2.end());
    for (int i = 0; i < n;i++){
        cout << nums1[i] <<" ";
    }
    cout << "\n";
    for (int i = 0; i < m; i++)
    {
        cout << nums2[i] << " ";
    }

        return 0;
}

