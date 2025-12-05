import turtle

ekran=turtle.Screen()
ekran.bgcolor("red")
kalem=turtle.Turtle()
kalem.color("white")
kalem.pensize(5)
kalem.begin_fill()
for i in range(5):
    kalem.forward(100)
    kalem.right(144)
    kalem.end_fill()
kalem.goto(0,0)
kalem.up()
kalem.goto(-200,-120)
kalem.down()
kalem.begin_fill()
kalem.circle(150)
kalem.end_fill()
kalem.color("red")
kalem.up()
kalem.goto(-140,-120)
kalem.down()
kalem.begin_fill()
kalem.circle(140)
kalem.end_fill()



turtle.done()



