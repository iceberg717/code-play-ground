class complex:
    
    def __init__(self, r, i):
        self.r = r
        self.i = i
    def __add__(self, p2):
        return  complex(self.r + p2.r , self.i + p2.i)
    def __mul__(self, e2):
        return complex(self.r*e2.r , self.i*e2.i)
    def __str__(self):
        return  f"{self.r}+{self.i}i" 
   
       
a = complex(1,2)
b = complex(2,3)
print (a + b)
print(a * b)