#include<bits/stdc++.h>
using namespace std;
int pnc(int n,int r){
    int res = 1;
    for (int i = 0; i < r;i++){
        res = res * (n - i);
        res = res / (i + 1);
    }
    return res;
}
int findrow(){
    int n = 6;
    for (int c = 1;c<=n;c++){
        cout << pnc(n - 1, c - 1) << " ";
    }
}
int triangle(){
    int n = 7,r=1;
    for (int i = 1; i < n; i++){
        for (int j = 1; j <= i;j++){
            cout << pnc(r - 1, j - 1) << " ";
        }
        cout << "\n";
        r++;
        }
}
int main(){
    triangle();
    return 0;
}