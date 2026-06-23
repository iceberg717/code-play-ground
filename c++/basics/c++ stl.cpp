#include<bits/stdc++.h>
using namespace std;
int main(){
   vector<int> v(5,100);
   v.push_back(1);
   for(vector<int>::iterator it = v.begin();it!=v.end();it++){
      cout << *it << " ";
   }
   cout << "\n";
   for(auto it=v.begin();it!=v.end();it++){
      cout << *it << " ";
   }
   /*
   other data structures like...\
   stack lifo-last in first out
   queue-fifo-first in first out
   list
   priority queue-element with largest value stays at top
   set - stores everything in sorted order and unique
   multiset-sorted but not unique
   unordered set-unique but not sorted
   map-its like dictionary in python stores like key value pair
   map-its like dictionary in python. stores like key value pair,keys should be unique, map stores unique keys in sorted order
   multimap-same as map but can store duplicate keys
   unorderedmap-same as map but not in sorted order
   sorting algorithm
   sort(a,a+n)
   sort(v.begin,v.end)
   */
   return 0;
}