#include <bits/stdc++.h>
using namespace std;
int main()
{
    int arr[] = {3, 1, -2, -5, 2, -4}, reg[6], n = 0, l = 0;
    for (int i = 0; i < 6; i++)
    {
        if (arr[i] > 0)
        {
            reg[2 * l] = arr[i];
            l++;
        }
        else
        {
            reg[(2 * n) + 1] = arr[i];
            n++;
        }
    }
    for (int i = 0; i < 6; i++)
    {
        cout << reg[i] << " ";
    }
    return 0;
}