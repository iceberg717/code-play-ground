#include<bits/stdc++.h>
using namespace std;
int ls(const vector<int> &v, int x)
{
    for (int i = 0; i < v.size(); i++)
    {
        if (v[i] == x)
        {
            return true;
        }
    }
    return false;
}
int brute() {

    vector<int> v = {102, 4, 100, 1, 101, 3, 2, 1, 1};
    int longest = 1,x,cnt;
    
    for (int i = 0; i < v.size();i++){
        x = v[i];
        cnt = 1;
        while(ls(v,x+1)==true){
            x = x + 1;
            cnt = cnt + 1;
        }
        longest = max(longest, cnt);
    }
    return longest;
}
int better(){
    vector<int> v = {102, 4, 100, 1, 101, 3, 2, 1, 1};
    int cntcur = 0, smlr = INT_MIN,longest=0;
    sort(v.begin(), v.end());
    for (int i = 0; i < v.size(); i++)
    {
        if(v[i]-1==smlr){
            cntcur++;
            smlr = v[i];
        }
        else if(v[i]!=smlr){
            cntcur = 1;
            smlr = v[i];
        }
        longest = max(cntcur, longest);
    }
    return longest;
}
int main(){
    vector<int> v = {102, 4, 100, 1, 101, 3, 2, 1, 1};
    cout << brute();
    cout << "\n"<< better();
    return 0;
}