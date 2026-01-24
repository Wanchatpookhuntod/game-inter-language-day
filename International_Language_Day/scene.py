import pygame
from UI import Text, Image, Button
from video import VideoPixel



load_image_console = pygame.image.load("assets/images/console_new.png")

def sprite_sheet(sheet, frame_x, frame_y, width, height):
    rect = pygame.Rect(frame_x, frame_y, width, height)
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

btn_reset_sheet = [27, 0, 12, 12]
btn_scene_sheet = [40, 0, 12, 12]
btn_stop_sheet = [53, 0, 12, 12]
btn_next_sheet = [66, 0, 12, 12]

d_screen = [79, 0, 52, 38]

btn_reset = sprite_sheet(load_image_console, *btn_reset_sheet)
btn_scene = sprite_sheet(load_image_console, *btn_scene_sheet)
btn_stop = sprite_sheet(load_image_console, *btn_stop_sheet)
btn_next = sprite_sheet(load_image_console, *btn_next_sheet)

dis_screen = sprite_sheet(load_image_console, *d_screen)

class Scene:
    def __init__(self, screen):
        self.screen = screen
        self.image_console = Image("assets/images/console.png", scale=3.0)
        self.image_console.set_position(0.5, 0.85, center=True)
        self.Text = Text(self.screen)

        self.video = VideoPixel()
        self.video.open_camera()

        self.clicked = False
        self.btn_rect_reset = pygame.Rect(0, 0, 1, 1)

        # พิกัดปุ่มบน "original image"
        self.btn_reset_pos = (132, 26)
        self.btn_reset_size = btn_reset.get_size()  # (12,12)
        self.num_click = 0
        self._pressed_reset = False


    def rect_btn(self, image, pos, size, ratio_scale):
        s = ratio_scale
        ox, oy = pos
        bw, bh = size

        sx = image.rect.left + int(ox * s)
        sy = image.rect.top  + int(oy * s)
        sw = max(1, int(bw * s))
        sh = max(1, int(bh * s))
        return pygame.Rect(sx, sy, sw, sh)


    def console(self):
        # 1) คำนวณ ratio+rect ของกรอบก่อน (เพื่อรู้ตำแหน่งกรอบบนหน้าจอ)
        self.image_console.update_scale(self.screen.get_size())

        w_scr, h_scr = self.screen.get_size()
        ratio = min(w_scr / self.image_console.BASE_W, h_scr / self.image_console.BASE_H)
        s = self.image_console.scale * ratio

        # 2) สร้าง base สำหรับประกอบ UI (กัน blit ทับสะสม)
        base = self.image_console.original_image.copy()

        # 3) blit UI ลง base
        base.blit(hp1, (94, 30))
        base.blit(hp2, (94, 30))
        base.blit(hp3, (94, 30))

        base.blit(btn_reset, self.btn_reset_pos)
        base.blit(btn_scene, (154, 26))
        base.blit(btn_stop, (176, 26))
        base.blit(btn_next, (198, 26))

        frame = self.video.run()
        frame_rgb = self.video.frame_to_pygame(frame)  # ควรคืน pygame.Surface
        if frame_rgb is not None:
            base.blit(frame_rgb, (19, 4))
        base.blit(dis_screen, (16, 0))

        # 4) เอา base ที่ประกอบแล้วไป scale เป็น current_image
        new_w = max(1, int(self.image_console.width * self.image_console.scale * ratio))
        new_h = max(1, int(self.image_console.height * self.image_console.scale * ratio))
        self.image_console.current_image = pygame.transform.scale(base, (new_w, new_h))
        self.image_console.rect = self.image_console.current_image.get_rect(center=self.image_console.rect.center)

        # อัพเดท rect ปุ่มสำหรับการคลิก
        self.btn_rect_reset = self.rect_btn(self.image_console, self.btn_reset_pos, self.btn_reset_size, s)
        self.image_console.draw(self.screen)


    def handle_event(self, event):
        action = False
        # กดเมาส์ลง
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.btn_rect_reset.collidepoint(event.pos):
                self._pressed_reset = True   # เริ่มกดบนปุ่ม
            else:
                self._pressed_reset = False

        # ปล่อยเมาส์ (ยิงครั้งเดียวที่นี่)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self._pressed_reset and self.btn_rect_reset.collidepoint(event.pos):
                action = True  # ส่งครั้งเดียว
            self._pressed_reset = False

        return action


if __name__ == "__main__":
    import sys
    pygame.init()
    screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
    pygame.display.set_caption("Scene")
    running = True
    clock = pygame.time.Clock()

    scene = Scene(screen)

    click = None
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if scene.handle_event(event):
                print("RESET CLICK ONCE!")
                scene.num_click += 1
                    # print(click)

        screen.fill((50, 50, 50))
        scene.console()
        
        pygame.display.flip()
    pygame.quit()
    sys.exit()