import pygame
import sys

# Инициализация Pygame
pygame.init()

# Настройки экрана
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Mortol Combat")

# Цвета
white = (255, 255, 255)
black = (0, 0, 0)

# Персонажи
player_width = 50
player_height = 100
player_speed = 5
player1_pos = [100, screen_height // 2 - player_height // 2]
player2_pos = [screen_width - 100 - player_width, screen_height // 2 - player_height // 2]

# Флаги для атаки
player1_attacking = False
player2_attacking = False

# Функция для отрисовки персонажей
def draw_players():
    pygame.draw.rect(screen, black, (player1_pos[0], player1_pos[1], player_width, player_height))
    pygame.draw.rect(screen, black, (player2_pos[0], player2_pos[1], player_width, player_height))

# Основной игровой цикл
running = True
while running:
    screen.fill(white)
    
    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player1_attacking = True
            if event.key == pygame.K_RCTRL:
                player2_attacking = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_SPACE:
                player1_attacking = False
            if event.key == pygame.K_RCTRL:
                player2_attacking = False

    # Обработка движения персонажей
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player1_pos[0] -= player_speed
    if keys[pygame.K_d]:
        player1_pos[0] += player_speed
    if keys[pygame.K_LEFT]:
        player2_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player2_pos[0] += player_speed

    # Обработка атаки
    if player1_attacking:
        pygame.draw.rect(screen, (255, 0, 0), (player1_pos[0] + player_width, player1_pos[1], 10, player_height))
    if player2_attacking:
        pygame.draw.rect(screen, (0, 255, 0), (player2_pos[0] - 10, player2_pos[1], 10, player_height))

    # Проверка на столкновение
    if player1_pos[0] + player_width >= player2_pos[0] - 10 and player1_pos[0] + player_width <= player2_pos[0] and player1_attacking:
        print("Игрок 1 победил!")
        running = False
    if player2_pos[0] - 10 <= player1_pos[0] + player_width and player2_pos[0] - 10 >= player1_pos[0] and player2_attacking:
        print("Игрок 2 победил!")
        running = False

    # Отрисовка персонажей
    draw_players()

    # Обновление экрана
    pygame.display.flip()

    # Ограничение FPS
    pygame.time.Clock().tick(60)

# Завершение работы Pygame
pygame.quit()
sys.exit()
