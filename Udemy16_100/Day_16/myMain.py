import turtle
from turtle import Turtle, Screen

tom = Turtle()
jerry = Turtle()

tom.shape("turtle")
jerry.shape("turtle")
tom.color("red")
jerry.color("blue")
tom.left(90)
jerry.left(90)
tom.forward(205)
tom.right(45)
tom.forward(45)
tom.right(135)
tom.forward(241)


my_screen = Screen()
print(tom)
my_screen.exitonclick()

print(my_screen.canvwidth, my_screen.canvheight)
