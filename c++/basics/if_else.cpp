#include<bits/stdc++.h>
using namespace std;
int main(){
    int x;
    cin >> x;
    cout << "entered age:" << x << "\n";
    if(x >= 18){
        cout << "you are an adult";
    }
    else if(x <= 0){
        cout << "enter valid age!!!!";
    }
    else{
        cout << "you are minor";
    }
    return 0;
}