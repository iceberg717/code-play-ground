import random
class train:
    def __init__(self, train_no):
        self.train = train_no
    
        

    
    def book_ticket(self):
        print(f"your ticket no is : {self.train}")
    def get_status(self, fro, to):
        print(f"from {fro} to {to}, no of available seats are:{random.randint(10,50)}")
    
    def fare(self):
        print(f"fare = {random.randint(100, 500)}")
mohit = train(52)
mohit.book_ticket()
mohit.get_status("delhi","mumbai")
mohit.fare()
