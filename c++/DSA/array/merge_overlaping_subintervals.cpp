#include<bits/stdc++.h>
using namespace std;
int main(){
    vector<vector<int>> v = {
        {1, 3},
        {2, 6},
        {8, 10},
        {15, 18},
        {17, 20},
        {21, 25},
        {24, 30}};
    int n = v.size();
    sort(v.begin(), v.end());
    vector<vector<int>> ans;
    for (int i = 0; i < n;i++){
        int st = v[i][0];
        int end = v[i][1];
        if(!ans.empty() && end<=ans.back()[1]){
            continue;
        }
        for (int j = i + 1; j < n;j++){
            if(v[j][0]<=end){
                end = max(end, v[j][1]);
            }
            else{
                break;
            }
        }
        ans.push_back({st, end});
    }

        return 0;
}