import turtle

screen = turtle.Screen()
screen.title("Simple Drawing App")
drawer = turtle.Turtle()
drawer.speed(0)
drawer.pensize(3)
drawer.penup()

def draw(x, y):
    drawer.goto(x, y)
    drawer.pendown()
    drawer.circle(5)
    drawer.penup()

screen.onscreenclick(draw)
screen.mainloop()