class employee:
    raise_amount = 1.04
    def __init__ (self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
    def full_name(self):
        return f"{self.first} {self.last}"
    def apply_raise(self):
         self.pay = int(self.pay * employee.raise_amount)
    
    @classmethod
    def set_raise_amt(cls,amount):
        cls.raise_amount = amount
    
emp_1 = employee("mohit","chauhan",50000)
emp_2 = employee("test","user",60000)

# print(emp_1)
# print(emp_2)

# print(emp_1.first+" "+emp_1.last)
# print(emp_2.first+" "+emp_2.last)
print("--------------")
print(emp_1.full_name())
print(emp_2.full_name())
# print(emp_1.pay)
# emp_1.apply_raise()
# print(emp_1.pay)
employee.set_raise_amt(1.05)
print(employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)