#include<bits/stdc++.h>
using namespace std;
void optimal (vector<vector<int>> &matrix)
{
    // int col = {0} -> matrix[..][j]
    // int row = {0} -> matrix[i][..]
    int col0 = 1;
    int n = matrix.size();
    int m = matrix[0].size();
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < m; j++)
        {
            if (matrix[i][j] == 0)
            {
                matrix[i][0] = 0;
                if (j != 0)
                {
                    matrix[0][j] = 0;
                }
                else
                {
                    col0 = 0;
                }
            }
        }
    }
    for (int i = 1; i < n; i++)
    {
        for (int j = 1; j < m; j++)
        {
            if (matrix[i][j] != 0)
            {
                if (matrix[0][j] == 0 || matrix[i][0] == 0)
                {
                    matrix[i][j] = 0;
                }
            }
        }
    }
    if (matrix[0][0] == 0)
    {
        for (int j = 0; j < m; j++)
            matrix[0][j] = 0;
    }
    if (col0 == 0)
    {
        for (int i = 0; i < n; i++)
            matrix[i][0] = 0;
    }
}
int r = 4, c = 4;
int row[4]={0}, column[4]={0};
int main(){
    int r = 4, c = 4;
    int arr[4][4] = {1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1};
    
    for (int i = 0; i < 4;i++){
        for (int j = 0; j < 4;j++){
            if(arr[i][j]==0){
                row[i] = 1;
                column[j] = 1;
            }
        }
    }
    for (int i = 0; i < 4;i++){
        for (int j = 0; j < 4;j++){
            if(row[i] || column[j]){
                arr[i][j] = 0;
            }
        }
    }
    for (int i = 0; i < 4; i++)
    {
        cout <<  "\n";
        for (int j = 0; j < 4; j++)
        {
            cout << arr[i][j] << " ";
        }
    }
        return 0;
}