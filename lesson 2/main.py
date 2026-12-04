import pgzrun
import pygame
from random import randint
score=0
game_duration = 30  # Game duration in seconds
start_time=0

WIDTH = 800
HEIGHT = 600
game_over = False

stars = Actor("star")
stars.pos = (randint(0, WIDTH), randint(0, HEIGHT))

space_ship = Actor("spaceship")
space_ship.pos = (WIDTH // 2, HEIGHT // 2)


def draw():
    screen.clear()
    if not game_over:
        stars.draw()
        space_ship.draw()
        screen.draw.text(f"Score: {score}", (10, 10), fontsize=30, color="white")
        remaining_time = max(0, int(game_duration - (pygame.time.get_ticks() - start_time) / 1000))
        screen.draw.text(f"Time: {remaining_time}", (WIDTH - 150, 10), fontsize=30, color="white")
    if game_over:
        screen.draw.text("Game Over!", (WIDTH // 2 - 100, HEIGHT // 2), fontsize=50, color="red")
        screen.draw.text(f"Final Score: {score}", (WIDTH // 2 - 100, HEIGHT // 2 + 60), fontsize=40, color="white")

def update():
    global score
    if keyboard.left:
        space_ship.x -= 10
    if keyboard.right:
        space_ship.x += 10
    if keyboard.up:
        space_ship.y -= 15
    if keyboard.down:
        space_ship.y += 10

    # Keep the spaceship within the screen boundaries
    space_ship.x = max(0, min(WIDTH, space_ship.x))
    space_ship.y = max(0, min(HEIGHT, space_ship.y))

    if space_ship.colliderect(stars):
        stars.pos = (randint(0, WIDTH), randint(0, HEIGHT))
        score += 1
    
def time_up():
    global game_over
    game_over = True
clock.schedule(time_up, 30.0)  # Set the game duration to 30 seconds

pgzrun.go()