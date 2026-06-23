from random import randint
n = randint(1, 100)
guesses = 0
a = -1
while(b!=n):
    b = int(input("Guess the number: "))
    if(a>n):
        print("Lower number please!")
    else:
        print("higher number please!")
    guesses +=1
print(f"You have guessed the  number {b} correctly in {guesses} guesses")