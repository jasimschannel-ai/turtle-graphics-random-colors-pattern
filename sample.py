import turtle
import random
turtle.speed(0)
colors = ['red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
fill_colors = ['red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
turtle.fillcolor(random.choice(fill_colors))
turtle.begin_fill()
for i in range(18):
    turtle.pencolor(random.choice(colors))
    turtle.circle(50)
    turtle.left(20)
turtle.end_fill()
turtle.done()