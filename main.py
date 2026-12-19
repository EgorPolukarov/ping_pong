import pygame
import sys

pygame.init()
width = 1000
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Самый крутой пинг-понг")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 52)

white = (255, 255, 255)
black = (0, 0, 0)
blue = (0, 0, 255)
red = (255, 0, 0)


left_paddle = pygame.Rect(30, height // 2 - 50, 15, 100)
right_paddle = pygame.Rect(width - 45, height // 2 - 50, 15, 100)
ball = pygame.Rect(width // 2 - 10, height // 2 - 10, 20, 20)

paddle_radius = 8
paddle_speed = 6
start_speed = 5
speed_up = 1.05
max_speed = 10

ball_dx = start_speed
ball_dy = start_speed

score_left = 0
score_right = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and left_paddle.top > 0:
        left_paddle.y -= paddle_speed
    if keys[pygame.K_s] and left_paddle.bottom < height:
        left_paddle.y += paddle_speed
    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= paddle_speed
    if keys[pygame.K_DOWN] and right_paddle.bottom < height:
        right_paddle.y += paddle_speed

    ball.x += ball_dx
    ball.y += ball_dy

    if ball.top <= 0 or ball.bottom >= height:
        ball_dy = -ball_dy

    if ball.left <= 0:
        score_right += 1
        ball.center = (width // 2, height // 2)
        ball_dx = start_speed
        ball_dy = start_speed if ball_dy > 0 else -start_speed

    if ball.right >= width:
        score_left += 1
        ball.center = (width // 2, height // 2)
        ball_dx = -start_speed
        ball_dy = start_speed if ball_dy > 0 else -start_speed

    if (ball.colliderect(left_paddle) and ball_dx < 0) or (ball.colliderect(right_paddle) and ball_dx > 0):
        ball_dx = -ball_dx
        if abs(ball_dx) < max_speed:
            ball_dx *= speed_up
            ball_dy *= speed_up

    screen.fill(black)
    pygame.draw.rect(screen, blue, left_paddle, border_radius=paddle_radius)
    pygame.draw.rect(screen, red, right_paddle, border_radius=paddle_radius)
    pygame.draw.ellipse(screen, white, ball)
    pygame.draw.aaline(screen, white, (width // 2, 0), (width // 2, height))

    score_text = font.render(f"{score_left} : {score_right}", True, white)
    screen.blit(score_text, (width // 2 - score_text.get_width() // 2, 20))

    pygame.display.flip()
    clock.tick(60)