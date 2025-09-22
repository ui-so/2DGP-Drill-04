from pico2d import *

open_canvas()

grass = load_image('grass.png')
Tiny_hero = [load_image('Walk.png'), load_image('Hurt.png'),
             load_image('RunAttack1.png'),load_image('Jump.png'),
             load_image('Death.png')]

def Tiny_hero_Animation(count, num):
    for cnt in range(0,5):
        for frame in range(count):
            clear_canvas()
            grass.draw(400,30)
            Tiny_hero[num].clip_draw(frame*42,0,42,42,450,350, 600,600)
            update_canvas()
            delay(0.2)
    delay(1)
    return num + 1

Image_frame = [6,4,6,8,8]

while True:
    num = 0
    for x in Image_frame:
        num = Tiny_hero_Animation(x,num)


close_canvas()
