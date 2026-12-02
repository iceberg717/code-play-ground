#include<bits/stdc++.h>
using namespace std;

void f(int i){
    if(i==0) return ;
    cout << i << "\n";
    i--;
    f(i);
}
void f2(int i,int n){
    if(i>n) return;
    cout << "hello" << "\n";
    i++;
    f2(i,n);
}
void f3(int i,int n){
    if(i>n) return;
    f3(i+1,n);
    cout << i << "\n";
}
int f4(int i){
    if(i==0) return 0;
    return i + f4(i-1);

}
int f5(int i){
    if (i==1) return 1;
    return i*f5(i-1);
}
int f6(int i,int a[],int n){
    if (i>=n-1) return 0;
    swap(a[i],a[n]);
    f6(i+1,a,n);
}
int f7(int i,char str[],int j){
    if (i>=j) return 0;
    swap(str[i],str[j]);
    f7(i+1,str, j-1);
}
int f8(int i,int j,int n){
    if (i>n) return 0;
    cout << i <<" ";
    
    f8(j,i+j,n);
    return 0;
}
int f9(int n){
    if (n==2) return 1;
    if (n==1) return 0;
    return f9(n-1)+f9(n-2);
}

int main(){
    int i=0,n,j=1;
    cout << "enter number:";
    cin >> n;
    f9(n);
    cout << f9(n);
    return 0;
}