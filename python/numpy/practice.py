import numpy as np
# a = np.random.randint(10,size=(10,10))
# print(a)
# t = np.sum(a)
# print(t)
# avg  = t/100
# print(f"average = {avg}")
# avg2 = a.mean()
# print(avg2)

# a = np.array([1,2,3,4,5,6])
# new = a.reshape([2,3])
# print(new)

# a = np.ones([5,5],dtype=int)
# print(a)
# b = np.zeros([3,3],dtype=int)
# print(b)
# a[1:4,1:4]= b
# print(a)

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# arr[0:10:2]= -1
# print(arr)

# import numpy as np
# i = 0
# x = np.array([1, -1, 2, 5, 8])
# while(i<4):
#     diff  = x[i] - x[i+1]
#     i += 1
#     print(diff)

# # Slicing trick: [all elements from index 1] minus [all elements up to the last index]
# diff = x[1:] - x[:-1]
# print(diff)  

matrix = np.array([[1, 2, 3],[7, 8, 9]])
v1 = matrix[0,:]
v2 = matrix[1,:]
print(v1)
print(v2)
new_m = np.vstack([v2,v1])
print(new_m)

