import pygame
import sys
from UI import Text
from true_or_false import TrueOrFalse
from menu import Menu, Image

# -----------------------------
# Config
# -----------------------------
BASE_W, BASE_H = 1280, 720

TYPE_SPEED = 30
WAIT_DURATION = 5

KEY_TRUE = pygame.K_y
KEY_FALSE = pygame.K_n
KEY_FULLSCREEN = pygame.K_f

text_8bit = Text()

# Main
# -----------------------------
pygame.init()

screen = pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)
pygame.display.set_caption("English Quiz")
clock = pygame.time.Clock()


fullscreen = False
running = True

gesture_cooldown = 0.0
GESTURE_COOLDOWN_TIME = 2  # กันตอบซ้ำ 0.8 วิ

scene_menu = Menu(screen)
scene_true_or_false = TrueOrFalse(screen)

current_scene = scene_menu.name_scene
old_scene = None

while running:
    dt = clock.tick(60) / 1000.0



    win_w, win_h = screen.get_size()

    # -----------------------------
    # Events
    # -----------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            if not fullscreen:
                screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
        elif event.type == pygame.KEYDOWN:
            if event.key == KEY_FULLSCREEN:
                fullscreen = not fullscreen
                screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) if fullscreen else pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)

        if current_scene == "menu":
            scene_result = scene_menu.event_btn_trueorfalse(event)
            if scene_result:
                current_scene = scene_result
        elif current_scene == "true_or_false":
            scene_result = scene_true_or_false.event_btn_backmenu(event)
            if scene_result:
                current_scene = scene_result

    # -----------------------------
    # Update
    # -----------------------------
    screen.fill((20, 20, 20))
    
    # Handle scene changes
    if current_scene != old_scene:
        print(f"Scene changed from {old_scene} to {current_scene}")

        if old_scene == "true_or_false" and current_scene != "true_or_false":
            # Close camera when leaving true_or_false scene
            if hasattr(scene_true_or_false, 'video') and hasattr(scene_true_or_false.video, 'close_camera'):
                scene_true_or_false.video.close_camera()
        elif current_scene == "true_or_false" and old_scene != "true_or_false":
            # Reset camera state when entering true_or_false scene
            scene_true_or_false.is_opencam = True
            scene_true_or_false.scene_entered = True
        old_scene = current_scene

    if current_scene == "menu":
        scene_menu.run(dt)
        
    elif current_scene == "true_or_false":
        scene_true_or_false.run(dt)

    # -----------------------------
    # Draw
    # -----------------------------
    # text_8bit.draw(screen, "hello", (.1, .6), 120, color="lightgreen", center=False)

    pygame.display.flip()

pygame.quit()
sys.exit()
