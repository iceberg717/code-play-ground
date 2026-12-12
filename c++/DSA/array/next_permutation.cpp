#include <bits/stdc++.h>
using namespace std;
int main()
{
    vector<int> nums = {2, 1, 5, 4, 3, 0, 0};
    int ind = -1;
    int n = nums.size();
    for (int i = n - 2; i >= 0; i--)
    {
        if (nums[i] < nums[i + 1])
        {
            ind = i;
            break;
        }
    }
    if (ind == -1)
    {
        reverse(nums.begin(), nums.end());
        return 0;
    }
    for (int i = n - 1; i > ind; i--)
    {
        if (nums[i] > nums[ind])
        {
            swap(nums[i], nums[ind]);
            break;
        }
    }
    reverse(nums.begin() + ind + 1, nums.end());
    for (int i = 0; i < n;i++){
        cout << nums[i] << " ";
    }
}
