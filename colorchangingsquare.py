import pygame
from pygame.locals import *
pygame.init()
WIDTH = 700
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("ColorChange")

squarewidth = 60
squareheight = 60
squarecolour = "orange"
squarex = 30
squarey = 30
run = True

while run:
     for i in pygame.event.get():
        if i.type == pygame.QUIT: 
            exit()
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT]:
            squarex -= 25
        if pressed[pygame.K_RIGHT]:
            squarex += 25
        if pressed[pygame.K_UP]:
            squarey -= 25
        if pressed[pygame.K_DOWN]:
            squarey += 25
        if squarex < 10:
            squarecolour = "yellow"
        elif squarex > 640:
            squarecolour = "pink"
        elif squarey < 10:
            squarecolour = "red"
        elif squarey > 640:
            squarecolour = "purple"
        else:
            squarecolour = "orange"
     screen.fill("black")

     pygame.draw.rect(screen,squarecolour,(squarex,squarey,squarewidth,squareheight))
     pygame.display.update()



    
