
import pygame
import random
import sys

pygame.init()

W, H = 400, 700
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("NIDHAL RACING")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 35)

car_x = 180
car_y = 520
speed = 5
score = 0
enemies = []

def draw_car(x, y, color):
    pygame.draw.rect(screen, color, (x, y, 55, 100), border_radius=12)
    pygame.draw.rect(screen, (120, 200, 255), (x+9, y+12, 37, 25))
    pygame.draw.rect(screen, (20, 20, 20), (x-5, y+18, 10, 25))
    pygame.draw.rect(screen, (20, 20, 20), (x+50, y+18, 10, 25))
    pygame.draw.rect(screen, (20, 20, 20), (x-5, y+65, 10, 25))
    pygame.draw.rect(screen, (20, 20, 20), (x+50, y+65, 10, 25))

running = True
game_over = False

while running:
    screen.fill((30, 130, 50))

    pygame.draw.rect(screen, (65, 65, 65), (40, 0, 320, H))

    for y in range(-20, H, 100):
        pygame.draw.rect(screen, (255,255,255), (195, y, 10, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            if event.pos[0] < W/2:
                car_x -= 45
            else:
                car_x += 45

    car_x = max(50, min(295, car_x))

    if not game_over:
        if random.randint(1, 35) == 1:
            enemies.append([random.choice([80, 175, 270]), -110])

        for enemy in enemies[:]:
            enemy[1] += speed
            draw_car(enemy[0], enemy[1], (220, 40, 40))

            if enemy[1] > H:
                enemies.remove(enemy)
                score += 1

            elif (abs(enemy[0]-car_x) < 50 and
                  abs(enemy[1]-car_y) < 90):
                game_over = True

        draw_car(car_x, car_y, (20, 90, 240))

        screen.blit(font.render(
            "SCORE: " + str(score), True, (255,255,255)), (10,10))

        screen.blit(font.render("LEFT", True, (255,255,255)), (55,650))
        screen.blit(font.render("RIGHT", True, (255,255,255)), (260,650))

    else:
        screen.blit(font.render("GAME OVER", True, (255,255,255)), (115,300))
        screen.blit(font.render("SCORE: "+str(score), True, (255,255,255)), (130,350))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
