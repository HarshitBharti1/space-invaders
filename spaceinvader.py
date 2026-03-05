import pygame
import random

pygame.init()

# screen
WIDTH = 800
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

# icon
icon = pygame.image.load("ufo.png")
pygame.display.set_icon(icon)

# background
background = pygame.image.load("background.jpg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# player
player_img = pygame.image.load("player.png")
player_x = 370
player_y = 420
player_speed = 6

# bullet
bullet_img = pygame.image.load("bullet.png")
bullet_x = 0
bullet_y = player_y
bullet_speed = 10
bullet_active = False

# enemies
enemy_img = pygame.image.load("enemy.png")
num_enemies = 7
enemies = []

for i in range(num_enemies):
    enemy = {
        "x": random.randint(0, WIDTH-64),
        "y": random.randint(50,150)
    }
    enemies.append(enemy)

enemy_speed = 2
enemy_direction = 1

# score
score = 0
font = pygame.font.Font(None, 36)

clock = pygame.time.Clock()
running = True

while running:

    clock.tick(60)

    # background
    screen.blit(background, (0,0))

    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not bullet_active:
                bullet_x = player_x + 16
                bullet_y = player_y
                bullet_active = True

    # player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= player_speed

    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # keep player inside screen
    player_x = max(0, min(WIDTH-64, player_x))

    # enemy movement
    move_down = False

    for enemy in enemies:
        enemy["x"] += enemy_speed * enemy_direction

        if enemy["x"] <= 0 or enemy["x"] >= WIDTH-64:
            move_down = True

    if move_down:
        enemy_direction *= -1
        for enemy in enemies:
            enemy["y"] += 5

    # bullet movement
    if bullet_active:
        bullet_y -= bullet_speed

        if bullet_y < 0:
            bullet_active = False

    # collision
    bullet_rect = pygame.Rect(bullet_x, bullet_y, 8, 16)

    for enemy in enemies:

        enemy_rect = pygame.Rect(enemy["x"], enemy["y"], 64, 64)

        if bullet_active and bullet_rect.colliderect(enemy_rect):
            score += 1
            bullet_active = False

            enemy["x"] = random.randint(0, WIDTH-64)
            enemy["y"] = random.randint(50,150)

    # draw player
    screen.blit(player_img, (player_x, player_y))

    # draw enemies
    for enemy in enemies:
        screen.blit(enemy_img, (enemy["x"], enemy["y"]))

    # draw bullet
    if bullet_active:
        screen.blit(bullet_img, (bullet_x, bullet_y))

    # draw score
    score_text = font.render("Score: " + str(score), True, (255,255,255))
    screen.blit(score_text, (10,10))

    pygame.display.update()

pygame.quit()