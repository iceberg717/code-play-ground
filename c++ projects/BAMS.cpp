#include <bits/stdc++.h>
using namespace std;
class account
{
public:
    int balance;

public:
    int virtual create_account()
    {
        cout << "enter balance:";
        cin >> balance;
        cout << "balance = " << balance;
    }
};
class savingsaccount : public account
{
public:
    void savings_multiplier()
    {
        cout << "\nyour interest rate for savings account is 10%\n";
        balance = balance * 1.1;
        cout << "your final balance is " << balance;
    }
};
int main()
{
    savingsaccount ac1;
    ac1.savings_multiplier();

    return 0;
}