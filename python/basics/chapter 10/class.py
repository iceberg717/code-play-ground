class student:
    name = "kid"
    std = "12th"
    salary = 10000
    def getinfo(self, ):
        print(f"the std is {self.name}, the salary is {self.salary}")
    @staticmethod
    def greet():
        print("good morning")  
    def __init__(self, name, std, salary ):
        print("thats a new string")
        self.name = name
        self.std = std
        self.salary = salary


rohan = student("hahd","cs",12000)
print(f"{rohan.name} \n{rohan.std} \n{rohan.salary}")

