from pico2d import *
import math
open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')
while True:
    x = 400
    y = 90
    X = -3/2*math.pi
    Y = -1/2*math.pi
    while(x<800):
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(x,90)
        x += 2
        delay(0.01)
    while(y<600):
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(800,y)
        y += 2
        delay(0.01)
    while(x>0):
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(x,600)
        x -= 2
        delay(0.01)
    while(y>90):
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(0,y)
        y -= 2
        delay(0.01)
    while(x<400):
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(x,90)
        x += 2
        delay(0.01)
    while(X<2*math.pi and Y<3/2*math.pi):
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(240*math.cos(X)+400,240*math.sin(Y)+330)
        X += 1/360*2*math.pi
        Y += 1/360*2*math.pi
        delay(0.01)

