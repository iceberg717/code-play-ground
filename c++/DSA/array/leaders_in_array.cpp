#include<bits/stdc++.h>
using namespace std;
int main(){
    vector<int> v = {10, 22, 12, 3, 0, 6};
    int n = v.size();
    int maxx = INT_MIN;
    vector<int> ans;
    int cnt = 0;

    for (int i = n - 1; i >= 0; i--)
    {
        if(v[i]>maxx){
            maxx = max(v[i], maxx);
            ans.push_back(v[i
            ]);
            cnt++;
        }
        else{
            maxx = max(v[i], maxx);
        }
    }
    for (int i = 0; i < ans.size();i++){
        cout << ans[i] << " ";
    }
        return 0;
}