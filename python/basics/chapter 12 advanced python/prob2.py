try:
     a = int(input("enter number 1 : "))
     b = int(input("enter number 2 : "))
     print(f"the division of the numbers is {a/b}")
except ZeroDivisionError as f:
        print("infinite")
        print(f)
except Exception as e:
        print(e)
finally:
        print("thanks")
