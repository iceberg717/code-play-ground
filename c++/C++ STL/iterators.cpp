#include <bits/stdc++.h>
using namespace std;
int main()
{
    vector<int> vec = {1, 2, 3, 4, 5};
    cout << "vec.begin: " << *vec.begin() << endl;
    cout << "vec.end: " << *vec.end() << endl; // points the value after n-1 which can be garbage or 0 depending on the compiler

    vector<int>::iterator it;
    for (it = vec.begin(); it != vec.end(); it++)
    {
        cout << *(it) << endl;
    }
    vector<int>::reverse_iterator itr;
    for (itr = vec.rbegin(); itr != vec.rend(); itr++)
    {
        cout << *(itr) << endl;
    }
    // can use auto for predefind
    for (auto i = vec.begin(); i != vec.end(); i++)
    {
        cout << *(i) << endl;
    }
    return 0;
}