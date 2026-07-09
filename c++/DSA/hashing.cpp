#include<bits/stdc++.h>
using namespace std;
int number_hash(){
    int n;
    cin >> n;
    int arr[n];
    for(int i=0;i<n;i++){
        cin >> arr[i];
    }
    for(int x=0;x<n;x++){
        cout << arr[x] << " ";
    }
    //precompute
    int hash[13]={0};
    for(int i=0;i<n;i++){
        hash[arr[i]] +=1;
    }
    int q;
    cin >> q;
    while(q--){
        int num;
        cin >> num;
        cout << endl << hash[num] << endl;
        //fetch
    }
    return 0;
}
int character_hash(){
    string s;
    cin >> s;
    int hash[26]={0};
    for(int i=0;i<s.size();i++){
        hash[s[i]-'a'] += 1;
    }
    int q;
    cin >> q;
    while(q--){
        char c;
        cin >> c;
        cout << hash[c-'a'] << "\n";
    }
    return 0;
}
int hash_using_map(){
    int n;
    cin >> n;
    int arr[n];
    for(int i=0;i<n;i++){
        cin >> arr[i];
    }
    map<int,int> mpp;
    for(int i=0;i<n;i++){
        mpp[arr[i]]++;
    }
    int q;
    cin >> q;
    while(q--){
        int number;
        cin >> number;
        cout << number<< "-" << mpp[number] << endl;
    }
}
int character_hash_using_map(){
    string s;
    cin >> s;
    
    map <char,int> m;
    for(char ch : s){
        m[ch]++;
    }
    int q;
    cin >> q;
    while(q--){
        char c;
        cin >> c;
        cout << m[c]<< endl;
    }

}
int main(){
    character_hash_using_map();
}
 