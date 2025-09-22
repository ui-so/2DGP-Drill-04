from pico2d import *

open_canvas()

grass = load_image('grass.png')
Tiny_hero = [load_image('Walk.png'), load_image('IDLE.png'),
             load_image('RunAttack1.png'),load_image('Jump.png'),
             load_image('DEATH.png')]

def Tiny_hero_Animation(count):
    clear_canvas()
    grass.draw(400,30)
    update_canvas()
    delay(0.1)

frame = 0
Image_frame = [6,4,6,8,8]

while True:
    for x in Image_frame:
        Tiny_hero_Animation(x)


close_canvas()

