import pygame
from random import randint
pygame.init()
screen= pygame.display.set_mode((600,600))
screen.fill((255,255,255))
pygame.display.update()

fruit_ninja = pygame.image.load("images/fruitninja.png")
candy_crush = pygame.image.load("images/candycrush.png")
roblox = pygame.image.load("images/roblox.png")
angry_birds=pygame.image.load("images/angrybirds.png")
temple_run=pygame.image.load("images/templerun.png")

fruit_ninja = pygame.transform.scale(fruit_ninja,(100,100))
candy_crush = pygame.transform.scale(candy_crush,(100,100))
roblox = pygame.transform.scale(roblox,(100,100))
angry_birds=pygame.transform.scale(angry_birds,(100,100))
temple_run=pygame.transform.scale(temple_run,(100,100))

screen.blit(fruit_ninja,(150,100))
screen.blit(candy_crush,(150,200))
screen.blit(roblox,(150,300))
screen.blit(angry_birds,(150,400))
screen.blit(temple_run,(150,500))

font = pygame.font.SysFont("Times New Roman",36)
text=font.render("Fruit Ninja",True,(0,0,0))
text1=font.render("Candy Crush",True,(0,0,0))
text2=font.render("Roblox",True,(0,0,0))
text3=font.render("Angry BIrds",True,(0,0,0))
text4=font.render("Temple Run",True,(0,0,0))

screen.blit(text,(350,100))
screen.blit(text1,(350,200))
screen.blit(text2,(350,300))
screen.blit(text3,(350,400))
screen.blit(text4,(350,500))

pygame.display.update()
r = randint(0,255)
g=randint(0,255)
b=randint(0,255)
clr=(r,g,b)

while 1:
    event = pygame.event.poll()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
    if event.type == pygame.MOUSEBUTTONDOWN:
        pos = pygame.mouse.get_pos()
        pygame.draw.circle(screen,
         ((clr)), (pos), 20 ,0)
        pygame.display.update()
    elif event.type == pygame.MOUSEBUTTONUP:
        pos2 = pygame.mouse.get_pos()
        pygame.draw.line(screen,((clr)),(pos),(pos2),5)
        pygame.draw.circle(screen,
         ((clr)), (pos2), 20 ,0)
        pygame.display.update()



