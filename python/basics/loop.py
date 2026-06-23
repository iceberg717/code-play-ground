from turtle import *
j = 200
i = Turtle()
i.penup()
i.right(90)
i.forward(100)
i.right(90)
i.forward(100)
i.right(90)
i.pendown()
bgcolor("red")
i.color("yellow")
while(j>0):
    i.forward(j)
    i.right(90)
    j -=10
    i.forward(j)
    i.right(90)
    j -= 10
    i.forward(j)
    i.right(90)
    j -=10
    i.forward(j)
    i.right(90)
    j -= 10
i.penup()
i.forward(5000)
i.pendown()
done()
