#include<bits/stdc++.h>
using namespace std;
void p1(){
int x,count=0;
    cout << "enter number:";
    cin >> x;
    for(int i=0;x!=0;i++){
        x = x/10;
        count++;
    }
    cout << "number of digits are " << count;
}
void p2(){
    int x,rev=0,org;
    cout << "enter number:";
    cin >> x;
    org = x;
    while(x!=0){
        int digit = x%10;
        rev = rev*10 + digit;
        x = x/10;
    }
    cout << "reversed number is " << rev;
    if(org==rev){
        cout << "\nnumber is palindrome";
    }
    else{
        cout << "\nnumber is not a palindrome";
    }
}
void p3(){
    int x,arm=0,org,a=0;
    cout << "enter number:";
    cin >> x;
    org = x;
    while(x!=0){
        int digit = x%10;
        arm = arm + digit*digit*digit;
        x = x/10;
    }
    cout << "cubic number is " << arm;
    if(org == arm){
        cout << "\nnumber is armstrong number";
    }
    else{
        cout << "\nnumber is not an armstrong number";
    }
}

int main(){
    p3();
    return 0;
}