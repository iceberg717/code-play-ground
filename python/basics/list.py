l1 = ["alpha","beta","gamma"]
l2 = ["delta"]
l1.append(l2)
print(l1)
l1.pop()
for i in l1:
    print(i)
for c in enumerate(l1):
    print(c)
course_str = " ".join(l1)
print(course_str)
new_list = course_str.split( )
print(new_list)