#include<bits/stdc++.h>
using namespace std;
int main(){
    vector<int> nums = {4, 3, 6, 2, 1, 1};
    int n = nums.size();
    int hash[nums.size()]={};
    for (int i = 0; i < n; i++)
    {
        hash[nums[i]]++;
    }
    for (int i = 1; i < n + 1; i++)
    {

        if (hash[i] == 2)
        {
            cout << i << "\n";
        }
        if (hash[i] == 0)
        {
            cout << i;
        }
    }
        return 0;
}