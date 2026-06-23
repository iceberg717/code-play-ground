#include<bits/stdc++.h>
using namespace std;
int sum(int num1,int num2){
    int n3 = num1 + num2;
    return n3;
}
int main(){
    int n1,n2;
    cin >> n1 >> n2 ;
    int result = sum(n1,n2);
    cout << result;
    return 0;
}