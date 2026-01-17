import pygame

pygame.init()

# 1. ดึงข้อมูลความละเอียดหน้าจอ (Monitor Resolution) ของเครื่องผู้ใช้
screen_info = pygame.display.Info()
screen_w = screen_info.current_w
screen_h = screen_info.current_h

screen = pygame.display.set_mode((screen_w, screen_h), pygame.RESIZABLE)
pygame.display.set_caption('Multi Media TRU')

clock = pygame.time.Clock()
fullscreen = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        # ตรวจจับการกดปุ่มบนคีย์บอร์ด
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            
            # กดปุ่ม 'F' เพื่อสลับ Full Screen / Windowed
            if event.key == pygame.K_f:
                fullscreen = not fullscreen
                if fullscreen:
                    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                else:
                    screen = pygame.display.set_mode((screen_w, screen_h), pygame.RESIZABLE)

    # ใส่สีพื้นหลังเล็กน้อยเพื่อให้เห็นความเปลี่ยนแปลง
    screen.fill((30, 30, 30)) 
    
    pygame.display.flip()
    clock.tick(30)

pygame.quit()