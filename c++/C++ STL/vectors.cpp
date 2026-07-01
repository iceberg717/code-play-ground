#include<bits/stdc++.h>
using namespace std;
int main(){
    vector<int> vec;
    vec.push_back(1);
    vec.push_back(2);
    vec.push_back(3);
    vec.emplace_back(4);

    vec.pop_back();
    cout << vec.size() << endl;
    cout << vec.capacity() << endl;
    for(int val : vec)
    {
        cout << val << " ";
    }

    cout << "\nvalue at index 2: " << vec[2] << " or " << vec.at(2);
    cout << "\nfront: " << vec.front();
    cout << "\nback: " << vec.back() << endl;

    vector<int> v ={0,5,10,15,20};
    for (int val:v){
        cout << val << " ";
    }
    cout << endl;
    vector<int> v2(5,0);
    for(int val:v2){
        cout << val << " ";   
    }
    cout << endl;
    vector<int> v3(v2);
    for(int val:v3){
        cout << val << " "; 
    }
    vec.erase(vec.begin());
    vec.erase(vec.begin()+1);
    
    cout << endl;
    for(int val : vec)
    {
        cout << val << " ";
    }
    vec.insert(vec.begin(),0);
    cout << endl;
    for (int val : vec){
        cout << val << " "; 
    }
    vec.clear();

    cout << "\n" << vec.size() << " " << vec.capacity();
    cout << "\nis empty : " << vec.empty() << endl; 
    return 0;
}