#include<bits/stdc++.h>
using namespace std;
int brute(){
    vector<int> v = {4, 2, 2, 6, 4};
    int n = v.size(),xorr,target =6;
    for (int i = 0; i < n; i++){
        xorr = 0;
        for (int j = i; j < n; j++)
        {
            xorr = v[j] ^ xorr;
            if(xorr==target){
                cout << i << " " << j << " \n";
            }
        }
        
    }

    return 0;
}
int main(){
    brute();
    return 0;
}