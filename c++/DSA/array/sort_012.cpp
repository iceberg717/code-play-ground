#include <bits/stdc++.h>
using namespace std;
int main()
{
    int arr[] = {0, 1, 2, 0, 1, 2, 1, 2, 0, 0, 0, 1}, cnt0 = 0, cnt1 = 0, cnt2 = 0;
    for (int i = 0; i < 12; i++)
    {
        if (arr[i] == 0)
        {
            cnt0++;
        }
        if (arr[i] == 1)
        {
            cnt1++;
        }
        if (arr[i] == 2)
        {
            cnt2++;
        }
    }
    for (int i = 0; i < cnt0; i++)
    {
        arr[i] = 0;
    }
    for (int i = cnt0; i < cnt1+cnt0; i++)
    {
        arr[i] = 1;
    }
    for (int i = cnt0+cnt1; i < cnt0+   cnt1+cnt2; i++)
    {
        arr[i] = 2;
    }
    for (int i = 0; i < 12;i++)
    {
        cout << arr[i];
    }
    return 0;
}