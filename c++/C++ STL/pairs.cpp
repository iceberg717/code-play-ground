#include <bits/stdc++.h>
using namespace std;
int main()
{
    pair<int, int> p = {1, 5};
    cout << p.first << endl
         << p.second << endl;
    pair<int, pair<char, int>> pe = {5, {'j', 1}};
    cout << pe.second.first << endl;
    vector<pair<int, int>> v = {{1, 2}, {3, 4}, {5, 6}};

    for (pair<int, int> p : v)
    {
        cout << p.first << " " << p.second << endl;
    }
    return 0;
}