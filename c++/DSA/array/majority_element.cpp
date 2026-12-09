#include <bits/stdc++.h>
using namespace std;
int hashmap()
{
    vector<int> v = {2, 2, 3, 3, 1, 2, 2};
    map<int, int> mpp;
    for (int i = 0; i < v.size(); i++)
    {
        mpp[v[i]]++;
    }
    for (auto it : mpp)
    {
        if (it.second > (v.size() / 2))
        {
            cout << it.first << " ";
        }
    }
}
int optimum()
{
    vector<int> v = {7, 7, 5, 7, 5, 1, 5, 7, 5, 5, 7, 7, 5, 5, 5, 5};
    int cnt = 0, el;
    for (int i = 0; i < v.size(); i++)
    {
        if (cnt == 0)
        {
            cnt = 1;
            el = v[i];
        }
        else if (v[i] == el)
        {
            cnt++;
        }
        else
        {
            cnt--;
        }
    }
    int cnt1 = 0;
    for (int i = 0; i < v.size(); i++)
    {
        if (v[i] == el)
            cnt1++;
    }
    if (cnt1 > (v.size() / 2))
    {
        return el;
    }
    return 0;
}
int main()
{
    int arr[] = {2, 2, 3, 3, 1, 2, 2};
    int hash[4] = {0, 0, 0, 0};
    for (int i = 0; i < 7; i++)
    {
        hash[arr[i]]++;
    }
    int max = 0;
    {
        for (int i = 0; i < 4; i++)
        {
            if (hash[i] > max)
            {
                max = i;
            }
        }
    }
    cout << max << " ";
    hashmap();
    int opt = optimum();
    cout << opt;
    return 0;
}