#include <bits/stdc++.h>
using namespace std;
int main()
{
    vector<int> v = {1, 2, -1, -2, 2, 0, -1};
    set<vector<int>> st;
    int n = v.size();
    for (int i = 0; i < n; i++)
    {
        for (int j = i + 1; j < n; j++)
        {
            set<int> hashset;
            for (int k = j + 1; k < n; k++)
            {
                int fourth = -(v[i] + v[j] + v[k]);
                if (hashset.find(fourth) != hashset.end())
                {
                    vector<int> temp = {v[i], v[j], v[k], fourth};
                    cout << v[i] << " " << v[j] << " " << v[k] << " " << fourth << " ";
                    sort(temp.begin(), temp.end());
                    st.insert(temp);
                }
                hashset.insert(v[k]);
                cout << "\n";
            }
        }
    }
    vector<vector<int>> ans(st.begin(), st.end());
    return 0;
}