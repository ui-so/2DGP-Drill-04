from pico2d import *

open_canvas()

grass = load_image('grass.png')
Tiny_hero_walk = load_image('Walk.png')
Tiny_hero_idle = load_image('IDLE.png')
Tiny_hero_runattack = load_image('RunAttack1.png')
Tiny_hero_jump = load_image('Jump.png')
Tiny_hero_death = load_image('DEATH.png')

def Tiny_hero_Animation(count):
    clear_canvas()
    grass.draw(400,30)
    update_canvas()
    delay(0.1)

frame = 0

while True:
    Tiny_hero_Animation(1)


close_canvas()

