#include <bits/stdc++.h>
using namespace std;
int main()
{
    list<int> l;
    l.push_back(1);
    l.push_back(2);
    l.push_front(3);
    l.push_front(5);

    for (int i : l)
    {
        cout << i << " ";
    }
    // all functions are as same as vectors
    return 0;
}