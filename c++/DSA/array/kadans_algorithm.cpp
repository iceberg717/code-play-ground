#include <bits/stdc++.h>
using namespace std;
int brute()
{
    vector<int> arr = {-2, -3, 4, -1, -2, 1, 5, -3};
    int maxx = 0;
    for (int i = 0; i < arr.size(); i++)
    {
        int sum = 0;
        for (int j = i; j < arr.size(); j++)
        {
            sum += arr[j];
            maxx = max(sum, maxx);
        }
    }
    cout << maxx << " ";
}
int kadans_algo()
{
    vector<int> arr = {-2, -3, 4, -1, -2, 1, 5, -3};
    int maxx = INT_MIN, sum = 0;
    for (int i = 0; i < arr.size(); i++)
    {
        sum += arr[i];

        if (sum > maxx)
        {
            maxx = sum;
        }

        if (sum < 0)
        {
            sum = 0;
        }
    }
    cout << maxx;
}
int main()
{
    // maximum subarray sum
    int arr[] = {-2, -3, 4, -1, -2, 1, 5, -3};
    brute();
    kadans_algo();

    return 0;
}