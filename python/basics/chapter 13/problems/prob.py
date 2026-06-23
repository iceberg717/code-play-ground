l = [65,15,25,35,25,44,68,55]
def func(n):
    if(n%5==0):
        return True
    return False
fl = filter(func,l)
print(list(fl))
