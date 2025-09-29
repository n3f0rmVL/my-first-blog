import pygame
from pygame.color import THECOLORS
import time

pygame.init()
show=pygame.display.set_mode((800,600))

dis_over=False
while not dis_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print(event)
            pygame.quit()

    show.fill(THECOLORS['gray'])
    font = pygame.font.SysFont('courierview', 40)
    text = font.render(('SNOWMAN'), True, THECOLORS['green'])


    screen_width = 800
    screen_height = 600

    #туловище снеговика
    ellipse_color = (255, 255, 255)
    ellipse_rect = pygame.Rect(273,375,240,240)
    pygame.draw.ellipse(show, ellipse_color, ellipse_rect)


    ellipse_rect = pygame.Rect(300,210,185,185)
    pygame.draw.ellipse(show, ellipse_color, ellipse_rect)


    ellipse_rect = pygame.Rect(325,90,135,145)
    pygame.draw.ellipse(show, ellipse_color, ellipse_rect)

    #части тела
    hand_color = (200, 100, 0)
    pygame.draw.line(show, hand_color, (300, 272), (250, 400), width=8)

#    pygame.draw.line(show, hand_color, (500, 272), (550, 400), width=8)
    pygame.draw.line(show, hand_color, (483, 272), (530, 400), width=8)

    eye_color = (0, 5, 40)
    ellipse_rect = pygame.Rect(355, 150, 15, 20)
    pygame.draw.ellipse(show, eye_color, ellipse_rect)

    ellipse_rect = pygame.Rect(417, 150, 15, 20)
    pygame.draw.ellipse(show, eye_color, ellipse_rect)

    pygame.draw.line(show, (255, 200, 0), (391, 180), (391, 210), width=9)

    chislo = 1

    while chislo < 7:
        if chislo == 1:
            chislo += 1
            show.blit(text, (50, 50))
            pygame.display.flip()
            time.sleep(1)

        elif chislo == 2:
            chislo += 1
            show.blit(text, (50, 200))
            pygame.display.flip()
            time.sleep(1)

        elif chislo == 3:
            chislo += 1
            show.blit(text, (50, 350))
            pygame.display.flip()
            time.sleep(1)

        elif chislo == 4:
            chislo += 1
            show.blit(text, (50, 500))
            pygame.display.flip()
            time.sleep(1)

        elif chislo == 5:
            chislo += 1
            show.blit(text, (50, 350))
            pygame.display.flip()
            time.sleep(1)

        elif chislo == 6:
            chislo += 1
            show.blit(text, (50, 200))
            pygame.display.flip()
            time.sleep(1)

        else:
            show.blit(text, (50, 50))
            pygame.display.flip()
            time.sleep(1)

    pygame.display.flip()

quit()