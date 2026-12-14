import pygame

pygame.init()

#rechnen in der sekunde
FPS = 60

# 1. Fenster
resolution = WIDTH, HEIGHT = (1024, 768)
screen = pygame.display.set_mode(resolution)
Clock = pygame.time.Clock()

#Spieler anlegen
w, h = 100, 100
x = (WIDTH - w) // 2
y = (HEIGHT - h) // 2
player = pygame.Rect(x, y, w, h)


# 2. Game loop
running = True
while running:

    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False
            
    # Rendering
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 0, 255), player)
    pygame.display.flip()
    Clock.tick(FPS)

bimbimbambam = bimbimbambam

pygame.QUIT
    