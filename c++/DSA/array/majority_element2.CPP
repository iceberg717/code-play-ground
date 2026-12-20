#include<bits/stdc++.h>
using namespace std;
int brute(){
    vector<int> v = {1, 1, 1, 3, 3, 2, 2, 2};
    map<int, int> mpp;
    int n = v.size(), count = 0;
    for (int i = 0; i < n;i++)
    {
        mpp[v[i]]++;
    }
    for(auto it:mpp){
        if(it.second>(n/3))
        {
            cout << it.first << " ";
        }
    }
    
}
int main(){
    brute();
    return 0;
}