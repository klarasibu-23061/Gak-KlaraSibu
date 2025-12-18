import pygame
import sys


pygame.init()


lebar_layar = 800
tinggi_layar = 600
layar = pygame.display.set_mode((lebar_layar, tinggi_layar))
pygame.display.set_caption("Ayam Transparan di Background Pink")


try:
    background = pygame.image.load('pink.webp').convert()
    background = pygame.transform.scale(background, (lebar_layar, tinggi_layar))
except:
    print("Error: Tidak dapat memuat 'pink.webp'")
    sys.exit()


try:
    ayam = pygame.image.load('ayam.webp').convert_alpha()
    ayam = pygame.transform.scale(ayam, (150,150))
    ayam.set_alpha(200)
except:
    print("Error: Tidak dapat memuat 'ayam.webp'")
    sys.exit()


pos_x = lebar_layar // 2 - 75
pos_y = tinggi_layar // 2 - 75


kecepatan = 5


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    tombol = pygame.key.get_pressed()

    
    if tombol[pygame.K_w]:
        pos_y -= kecepatan
    if tombol[pygame.K_s]:
        pos_y += kecepatan
    if tombol[pygame.K_a]:
        pos_x -= kecepatan
    if tombol[pygame.K_d]:
        pos_x += kecepatan

    
    if tombol[pygame.K_UP]:
        pos_y -= kecepatan
    if tombol[pygame.K_DOWN]:
        pos_y += kecepatan
    if tombol[pygame.K_LEFT]:
        pos_x -= kecepatan
    if tombol[pygame.K_RIGHT]:
        pos_x += kecepatan

    
    if pos_x < 0: pos_x = 0
    if pos_y < 0: pos_y = 0
    if pos_x > lebar_layar - 150: pos_x = lebar_layar - 150
    if pos_y > tinggi_layar - 150: pos_y = tinggi_layar - 150

    
    layar.blit(background, (0,0))

   
    layar.blit(ayam, (pos_x, pos_y))

    pygame.display.flip()
