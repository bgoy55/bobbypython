import turtle as t
import random as r
radii = 30
redcount = r.randint(0,10)
yellowcount = 10-redcount
t.speed(0)
t.penup()
t.setpos(0,150)
t.color("blue")
t.pendown()
t.write(f"Welcome to Blue Ridge Academy!", align="center", font=('Arial', 30, 'normal'))
t.penup()
t.setpos(0,80)
t.color("black")
t.pendown()
t.write(f"Yellows are {yellowcount} Positive Integer(s)", align="center", font=('Arial', 30, 'normal'))
t.penup()
t.setpos(0,-200)
t.pendown()
t.write(f"Reds are {redcount} Negative Integer(s)", align="center", font=('Arial', 30, 'normal'))
def drawcounters(colorv, countv, yvalue):
    t.color(colorv)
    for i in range(countv):
        t.penup()
        t.setpos(i*radii*2-270, yvalue)
        t.pendown()
        t.begin_fill()
        t.circle(radii)
        t.end_fill()
drawcounters("red", redcount, -120)
drawcounters("yellow", yellowcount, -20)
t.done()