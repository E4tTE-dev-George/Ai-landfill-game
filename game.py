import pygame
import sys

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800, 400))
clock = pygame.time.Clock()

# Player Settings (Capsule shape)
player_rect = pygame.Rect(100, 300, 30, 60) # Width 30, Height 60
color = (0, 128, 255) # Blue

# Physics Variables
vel_y = 0
speed = 5
gravity = 0.8
jump_height = -15
is_grounded = False

# Main Game Loop
while True:
    screen.fill((255, 255, 255)) # White background
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 1. Sliding Movement (Horizontal)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_rect.x -= speed
    if keys[pygame.K_RIGHT]:
        player_rect.x += speed

    # 2. Jumping Logic
    if keys[pygame.K_SPACE] and is_grounded:
        vel_y = jump_height
        is_grounded = False

    # 3. Gravity & Falling
    vel_y += gravity
    player_rect.y += vel_y

    # 4. Simple Floor Collision (Staying on the platform)
    if player_rect.bottom >= 350:
        player_rect.bottom = 350
        vel_y = 0
        is_grounded = True

    # 5. Drawing (The "Upright" Capsule)
    # Using border_radius makes the rectangle look like a capsule
    pygame.draw.rect(screen, color, player_rect, border_radius=15)
    
    # Draw Platform
    pygame.draw.rect(screen, (50, 50, 50), (0, 350, 800, 50))

    pygame.display.flip()
    clock.tick(60) # 60 Frames per second
