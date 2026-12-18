import pygame, random

pygame.init()
screen = pygame.display.set_mode((400, 600))
clock = pygame.time.Clock()

bird = pygame.Rect(80, 250, 30, 30)
pipes = []
velocity = 0
score = 0
font = pygame.font.SysFont(None, 40)

running = True
timer = 0

while running:
    clock.tick(60)
    screen.fill((100, 190, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            velocity = -8

    velocity += 0.4
    bird.y += velocity

    timer += 1
    if timer > 90:
        h = random.randint(150, 350)
        pipes.append([400, h])
        timer = 0

    for p in pipes[:]:
        p[0] -= 3
        top = pygame.Rect(p[0], 0, 60, p[1]-100)
        bottom = pygame.Rect(p[0], p[1], 60, 600-p[1])

        pygame.draw.rect(screen, (0, 180, 0), top)
        pygame.draw.rect(screen, (0, 180, 0), bottom)

        if bird.colliderect(top) or bird.colliderect(bottom):
            running = False

        if p[0] == 80:
            score += 1

    pygame.draw.ellipse(screen, (255, 220, 0), bird)
    screen.blit(font.render(str(score), True, (255,255,255)), (190, 30))

    if bird.y < 0 or bird.y > 600:
        running = False

    pygame.display.flip()

pygame.quit()