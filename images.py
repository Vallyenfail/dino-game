import pygame

pygame.init()

land = pygame.image.load(r'Effects and background/Land2.png')# Загрузили землю

cactus_img = [pygame.image.load('Objects/Cactus1.png'), pygame.image.load('Objects/Cactus2.png'),
              pygame.image.load('Objects/Cactus3.png')]

stone_img = [pygame.image.load('Objects/Rock1.jpg'), pygame.image.load('Objects/Rock2.jpg')]

cloud_img = [pygame.image.load('Objects/Cloud1.jpg'), pygame.image.load('Objects/Cloud2.jpg')]

dino_img = [pygame.image.load('Dino/Dino1.png'), pygame.image.load('Dino/Dino4.png'),
            pygame.image.load('Dino/Dino2.png'), pygame.image.load('Dino/Dino5.png'),
            pygame.image.load('Dino/Dino3.png')]

bird_img = [pygame.image.load('Bird/Bird1.png'), pygame.image.load('Bird/Bird2.png'),
            pygame.image.load('Bird/Bird3.png'), pygame.image.load('Bird/Bird4.png'),
            pygame.image.load('Bird/Bird5.png')]

health_img = pygame.image.load('Objects/heart.png')
# health_img = pygame.transform.scale()  #Трансформация

bullet_img = pygame.image.load('Effects and background/Shot.png')
bullet_img = pygame.transform.scale(bullet_img, (30, 9))

icon = pygame.image.load('Effects and background/CursorAttack.png')

# Летучие мыши (задание 3.5) - используем спрайты птиц как заглушку
bat_img = bird_img

# Щит (задание 3.7) - используем сердечко как заглушку
shield_img = health_img


def set_theme(num):
    global land
    land = pygame.image.load(r'Effects and background/Land{}.jpg'.format(num))
