# p value invested at the rate of r% for a duration of t years 
# where the interest is compounded every year
#a = p(1+r/n)**nt
# ci = a-p
n = 1
p = int(input("enter value: "))
r = int(input("enter percentage: "))
t = int(input("enter duration: "))
a = (p*(1+r/n)**(n*t))
print(a)
compound_interest = a-p
print(f"the compound interest is {compound_interest}")