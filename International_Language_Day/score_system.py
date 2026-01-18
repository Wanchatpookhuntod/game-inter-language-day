import pygame
import sys
import manage_json as db

pygame.init()

# ตั้งค่าหน้าจอ
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kids Learning - Login System")
clock = pygame.time.Clock()

# ฟอนต์
font_title = pygame.font.Font("Tahoma", 50)
font_input = pygame.font.Font("Tahoma", 60)
font_error = pygame.font.Font("Tahoma", 30)

# ตัวแปรระบบ
scene = "NAME"  # NAME, PASSWORD, REGISTER, SUCCESS
user_name = ""
user_pass = ""
error_msg = ""
current_game_score = 100 # ตัวอย่างคะแนนที่ได้

running = True
while running:
    screen.fill((30, 30, 30))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            error_msg = "" # ล้างข้อความผิดพลาดเมื่อพิมพ์ใหม่
            
            if event.key == pygame.K_ESCAPE:
                scene, user_name, user_pass = "NAME", "", ""

            if event.key == pygame.K_RETURN:
                if scene == "NAME" and user_name.strip():
                    user_data = db.get_user(user_name)
                    scene = "PASSWORD" if user_data else "REGISTER"
                
                elif scene == "PASSWORD":
                    user_data = db.get_user(user_name)
                    if user_data["password"] == user_pass:
                        db.update_score(user_name, current_game_score)
                        scene = "SUCCESS"
                    else:
                        error_msg = "❌ รหัสผ่านผิด! กรุณาลองใหม่ หรือกด ESC เพื่อเปลี่ยนชื่อ"
                        user_pass = ""

                elif scene == "REGISTER":
                    if len(user_pass) >= 4:
                        db.save_new_user(user_name, user_pass, current_game_score)
                        scene = "SUCCESS"
                    else:
                        error_msg = "❌ รหัสผ่านต้องมีอย่างน้อย 4 ตัวอักษร"

            elif event.key == pygame.K_BACKSPACE:
                if scene == "NAME": user_name = user_name[:-1]
                else: user_pass = user_pass[:-1]
            else:
                if event.unicode.isprintable():
                    if scene == "NAME": user_name += event.unicode
                    elif scene in ["PASSWORD", "REGISTER"]: user_pass += event.unicode

    # --- ส่วนการวาด (Drawing) ---
    # แสดงหัวข้อตามสถานะ
    titles = {
        "NAME": "ใส่ชื่อผู้ใช้งาน",
        "PASSWORD": f"สวัสดี {user_name}, ใส่รหัสผ่านของคุณ",
        "REGISTER": f"ยินดีต้อนรับคุณ {user_name}, กรุณาตั้งรหัสผ่าน",
        "SUCCESS": "บันทึกคะแนนเรียบร้อยแล้ว!"
    }
    
    title_surf = font_title.render(titles[scene], True, (255, 255, 255))
    screen.blit(title_surf, (WIDTH//2 - title_surf.get_width()//2, 150))

    if error_msg:
        err_surf = font_error.render(error_msg, True, (255, 100, 100))
        screen.blit(err_surf, (WIDTH//2 - err_surf.get_width()//2, 230))

    if scene != "SUCCESS":
        # วาดช่องรับข้อมูล
        input_box = pygame.Rect(WIDTH//2 - 250, 300, 500, 80)
        pygame.draw.rect(screen, (255, 255, 255), input_box, 2, border_radius=15)
        
        display_text = user_name if scene == "NAME" else "*" * len(user_pass)
        val_surf = font_input.render(display_text, True, (0, 255, 100))
        screen.blit(val_surf, (input_box.x + 20, input_box.y + 5))
        
        hint = font_error.render("กด ENTER เพื่อตกลง | ESC เพื่อเริ่มใหม่", True, (150, 150, 150))
        screen.blit(hint, (WIDTH//2 - hint.get_width()//2, 420))
    else:
        # หน้าจอสำเร็จ
        pygame.draw.circle(screen, (0, 200, 0), (WIDTH//2, HEIGHT//2 + 50), 60)
        check_surf = font_title.render("✓", True, (255, 255, 255))
        screen.blit(check_surf, (WIDTH//2 - 20, HEIGHT//2 + 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()