#include<bits/stdc++.h>
using namespace std;
int main(){
    int x;
    cin >> x;
    cout << "entered age:" << x << "\n";
    if(x >= 18){
        cout << "you are an adult\n";
        if(x>=55 && x<=57){
            cout << "eligible but retiring soon";
        }
        else if(x > 57){
            cout << "retired";
        }
    }
    
    
    else{
        cout << "not eligible";
    }
    return 0;
}