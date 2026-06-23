from functools import reduce
l = [1,2,3,4,5]
def even(a):
    if (a%2 != 0):
        return True
    return False
onlyodd = filter(even,l)
print(list(onlyodd))
def sum(a,b):
    return a+b
print(reduce(sum,l))




