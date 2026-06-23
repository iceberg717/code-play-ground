l = [1,2,3,4,5,6,7,8,9,10]
n = int(input("enter number: "))
l2 =[ f"{n}x{i}={n*i}" for i in l]
print(l2)
with open("tables.txt","a") as f:
    f.write(str(l2)+"\n")