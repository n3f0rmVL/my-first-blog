import pygame

pygame.init()
show=pygame.display.set_mode((1000,800))

dis_over=False
while not dis_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print(event)
            pygame.quit()
    r=pygame.Rect(150,100,200,200)
    pygame.draw.rect(show, (255, 240, 240), r, 0)

    r=pygame.Rect(300,240,30,60)
    pygame.draw.rect(show, (255, 15, 0), r, 0)
    r=pygame.Rect(320,270,10,3)
    pygame.draw.rect(show, (155, 155, 155), r, 0)

    screen_width = 1000
    screen_height = 800

    ellipse_color = (255, 245, 240)
    ellipse_rect = pygame.Rect(560,100,150,170)
    pygame.draw.ellipse(show, ellipse_color, ellipse_rect)
    pygame.display.flip()

    ellipse_color = (255, 245, 240)
    ellipse_rect = pygame.Rect(560,100,150,170)
    pygame.draw.ellipse(show, ellipse_color, ellipse_rect)
    pygame.display.flip()
quit()