from turtle import *
from colorsys import *
import recorder

tracer(10)
bgcolor("black")
pensize(2)
recorder.start("rainbow_orbit_spiral", every=3, zoom=1.6, center=(236, -8))

hue = 0
penup()
goto(270, -5)
pendown()

for i in range(250):
    color(hsv_to_rgb(hue, 1, 1))
    hue += 0.004
    circle(i, 190)
    forward(65)

circle(220, 90)

hideturtle()
recorder.stop()
done()
