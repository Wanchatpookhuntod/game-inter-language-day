import pygame
import sys
from UI import Text, Image

pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
clock = pygame.time.Clock() # เพิ่ม clock เพื่อคุม FPS

# โหลดภาพพร้อมใช้ convert_alpha เพื่อประสิทธิภาพ
load_image_console = pygame.image.load("assets/images/console_new.png").convert_alpha()

def sprite_sheet(sheet, frame_x, frame_y, width, height):
    rect = pygame.Rect(frame_x, frame_y, width, height)
    # ใช้ .copy() เพื่อให้ blit ทับได้โดยไม่ติด Lock
    image = sheet.subsurface(rect).copy()
    return image

console_sheet = [0, 23, 230, 47]
console = sprite_sheet(load_image_console, *console_sheet)

hp3_sheet = [0, 14, 26, 6]
hp3 = sprite_sheet(load_image_console, *hp3_sheet)

hp2_sheet = [0, 7, 18, 6]
hp2 = sprite_sheet(load_image_console, *hp2_sheet)

hp1_sheet = [0, 0, 9, 6]
hp1 = sprite_sheet(load_image_console, *hp1_sheet)


# 3. วาดลงบน console (พิกัด Y ต้องไม่เกิน 47)
# สมมติว่าอยากให้วางไว้แถวๆ ตรงกลางแนวตั้ง ลองใช้ Y = 20
console.blit(hp1, (94, 30)) 
console.blit(hp2, (94, 30)) 
console.blit(hp3, (94, 30)) 

btn_reset_sheet = [27, 0, 12, 12]
btn_scene_sheet = [40, 0, 12, 12]
btn_stop_sheet = [53, 0, 12, 12]
btn_next_sheet = [66, 0, 12, 12]

btn_reset = sprite_sheet(load_image_console, *btn_reset_sheet)
btn_scene = sprite_sheet(load_image_console, *btn_scene_sheet)
btn_stop = sprite_sheet(load_image_console, *btn_stop_sheet)
btn_next = sprite_sheet(load_image_console, *btn_next_sheet)

console.blit(btn_reset, (133, 25)) 
console.blit(btn_scene, (155, 25)) 
console.blit(btn_stop, (177, 25)) 
console.blit(btn_next, (199, 25)) 

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    
    # วาด console ที่ประกอบเสร็จแล้วลงบนหน้าจอหลัก
    screen.blit(console, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()