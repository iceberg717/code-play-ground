class vector:
    def __init__(self, i, j ,k):
        self.i = i
        self.j = j
        self.k = k
    def __add__(self,v2):
        result = vector(self.i+v2.i,self.j+v2.j,self.k+v2.k)
        return result
    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
        

a = vector(7,8,10)
print(a)