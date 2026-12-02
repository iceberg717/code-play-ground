#include <bits/stdc++.h>
using namespace std;
int main()
{
    int arr[5] = {1, 2, 8, 4, 5}, count = 0;
    int max = arr[0];
    int sec = arr[0];
    for (int i = 0; i < 4; i++)
    {
        if (arr[i] > arr[i + 1])
        {
            count = 1;
            break;
        }
    }
    if (count)
    {
        cout << "array is unsorted";
    }
    else
    {
        cout << "array is sorted";
    }
    return 0;
}
