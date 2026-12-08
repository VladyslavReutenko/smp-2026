"""Робота 13: проста гра на PyGame.

Запуск:     python praktyka/13-hra/hra.py
Перевірка:  python praktyka/13-hra/perevir.py
"""
import random
import sys

import pygame

pygame.init()

ШИРИНА, ВИСОТА = 640, 480
ekran = pygame.display.set_mode((ШИРИНА, ВИСОТА))
pygame.display.set_caption("Гра")
hodynnyk = pygame.time.Clock()
shryft = pygame.font.Font(None, 36)

# Стан гри
gravets = pygame.Rect(300, 420, 40, 40)
SHVYDKIST_GRAVTSIA = 5

voroh = pygame.Rect(100, 50, 30, 30)
voroh_dx = 4
voroh_dy = 3

rakhunok = 0
natysnuti = set()  # клавіші з подій KEYDOWN/KEYUP
pratsiuie = True


def klavisha(*kody):
    """Чи натиснута хоч одна з клавіш (за подіями або get_pressed)."""
    stan = pygame.key.get_pressed()
    return any(k in natysnuti or stan[k] for k in kody)


def novyi_voroh():
    """Ставить ворога у випадкове місце, подалі від гравця."""
    while True:
        voroh.x = random.randint(0, ШИРИНА - voroh.width)
        voroh.y = random.randint(0, ВИСОТА // 2)
        if not voroh.colliderect(gravets):
            break


while pratsiuie:
    # 1. Події
    for podiia in pygame.event.get():
        if podiia.type == pygame.QUIT:
            pratsiuie = False
        elif podiia.type == pygame.KEYDOWN:
            natysnuti.add(podiia.key)
        elif podiia.type == pygame.KEYUP:
            natysnuti.discard(podiia.key)

    # 2. Оновити стан: гравець
    if klavisha(pygame.K_LEFT, pygame.K_a):
        gravets.x -= SHVYDKIST_GRAVTSIA
    if klavisha(pygame.K_RIGHT, pygame.K_d):
        gravets.x += SHVYDKIST_GRAVTSIA
    if klavisha(pygame.K_UP, pygame.K_w):
        gravets.y -= SHVYDKIST_GRAVTSIA
    if klavisha(pygame.K_DOWN, pygame.K_s):
        gravets.y += SHVYDKIST_GRAVTSIA
    gravets.clamp_ip(ekran.get_rect())  # не виходить за екран

    # 2. Оновити стан: ворог рухається сам, відбивається від країв
    voroh.x += voroh_dx
    voroh.y += voroh_dy
    if voroh.left < 0 or voroh.right > ШИРИНА:
        voroh_dx = -voroh_dx
    if voroh.top < 0 or voroh.bottom > ВИСОТА:
        voroh_dy = -voroh_dy
    voroh.clamp_ip(ekran.get_rect())

    # 2. Оновити стан: зіткнення з наслідком
    if gravets.colliderect(voroh):
        rakhunok += 1
        novyi_voroh()

    # 3. Малювання: fill, потім усе інше, потім flip
    ekran.fill((20, 20, 40))
    pygame.draw.rect(ekran, (80, 200, 120), gravets)
    pygame.draw.rect(ekran, (220, 70, 70), voroh)
    tekst = shryft.render(f"Рахунок: {rakhunok}", True, (255, 255, 255))
    ekran.blit(tekst, (10, 10))
    pygame.display.flip()

    # 60 кадрів на секунду
    hodynnyk.tick(60)

pygame.quit()
sys.exit()