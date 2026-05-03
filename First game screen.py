import pygame

pygame.init()

screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("My first game screen")

# Colors
GREY = (58, 58, 58)


image = pygame.image.load("color-wheel.jpg")
image = pygame.transform.scale(image, (300, 300))

image_rect = image.get_rect(center=(250, 250))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(GREY)
    screen.blit(image, image_rect)

    pygame.display.update()

pygame.quit()
