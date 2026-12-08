#include <bits/stdc++.h>
using namespace std;
int main()
{
    int arr[7] = {1, 2, 3, 4, 5, 6, 7}, d = 2;
    int temp[d];
    for (int i = 0; i < d; i++)
    {
        temp[i] = arr[i];
    }
    for (int i = 0; i < 7; i++)
    {
        arr[i] = arr[i + d];
    }
    for (int i = 7 - d; i < 7; i++)
    {
        arr[i] = temp[i - (7 - d)];
    }
    for (int i = 0; i < 7; i++)
    {
        cout << arr[i] << " ";
    }
    return 0;
}
