# import pygame
# import sys
# from UI import Text
# from manage_json import load_quiz

# # --- การตั้งค่าเริ่มต้น ---
# pygame.init()
# text_tool = Text()

# BASE_W, BASE_H = 1280, 720
# screen = pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)
# pygame.display.set_caption("English Quiz - Time & Key Control")
# clock = pygame.time.Clock()

# # --- ฟอนต์และการคำนวณสัดส่วน ---
# FONT_PATH = "Fonts/TA_8bit/TA_8_bit.ttf"
# BASE_FONT_SIZE = 65

# def get_current_font(w, h, font_path=FONT_PATH, base_size=BASE_FONT_SIZE):
#     ratio = min(w / BASE_W, h / BASE_H)
#     size = max(12, int(base_size * ratio))
#     try:
#         return text_tool.font(font_path, size), ratio
#     except:
#         return pygame.font.SysFont("Arial", size), ratio

# # --- ฟังก์ชัน Typewriter ---
# def typewriter(text, index, speed, dt):
#     finished = False
#     if index < len(text):
#         index += speed * dt
#         index = min(index, len(text))
#     else:
#         finished = True
#     return index, text[:int(index)], finished

# # --- ฟังก์ชัน ตรวจสอบคำตอบ ---
# def logic_check_answer(user_answer, correct_answer):
#     if user_answer is None:
#         return False
#     elif user_answer == correct_answer:
#         return True
#     else:
#         return False

# # --- ตัวแปรสถานะเกม ---
# quiz_list = load_quiz("json/quiz.json")
# quiz_index = 0
# char_index = 0
# typing_speed = 30
# current_displayed_text = ""
# typing_finished = False
# game_over = False

# # ตัวแปรระบบเวลา
# wait_timer = 0
# WAIT_DURATION = 2.0  # รอ 2 วินาทีหลังจากพิมพ์จบ

# fullscreen = False
# running = True

# question_thai = ""
# question_eng = ""

# answer_pred = False
# answer_fact = False

# score = 0

# while running:
#     dt = clock.tick(60) / 1000.0
#     win_w, win_h = screen.get_size()
#     current_font, current_ratio = get_current_font(win_w, win_h, base_size=88)
#     current_font_eng, current_ratio_eng = get_current_font(win_w, win_h, base_size=48)
    
#     # --- 1. การจัดการ Event ---
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
        
#         elif event.type == pygame.VIDEORESIZE:
#             if not fullscreen:
#                 screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)

#         elif event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_f:
#                 fullscreen = not fullscreen
#                 screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN) if fullscreen else pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)
            
#             # กด N เพื่อข้ามทันที (ไม่ว่าจะพิมพ์เสร็จหรือไม่ก็ตาม)
#             if event.key == pygame.K_y or event.key == pygame.K_n:
#                 if not game_over:
#                     if quiz_index < len(quiz_list) - 1:
#                         quiz_index += 1
#                         char_index = 0
#                         wait_timer = 0
#                         typing_finished = False
#                     else:
#                         game_over = True

#                     if event.key == pygame.K_y:
#                         answer_pred = True
#                     elif event.key == pygame.K_n:
#                         answer_pred = False

#                     if logic_check_answer(answer_pred, answer_fact):
#                         score += 1 

#     # --- 2. อัปเดตตรรกะ (Update Logic) ---
#     if not game_over and quiz_index < len(quiz_list):
#         target_text = quiz_list[quiz_index]["คำถาม"]
#         q = target_text.split('(')
#         question_thai = q[0].strip()
#         question_eng = q[1].replace(')', '').strip()

#         aws_text = quiz_list[quiz_index]["คำตอบ"]
#         answer_fact = quiz_list[quiz_index]["เฉลย"]
        
#         # รันการพิมพ์ดีด
#         char_index, current_displayed_text, typing_finished = typewriter(question_thai, char_index, typing_speed, dt)
        
#         # ถ่ายโอนไปยังข้อถัดไปอัตโนมัติ (เฉพาะเมื่อพิมพ์เสร็จแล้วครบ 2 วินาที)
#         if typing_finished:
#             wait_timer += dt
#             if wait_timer >= WAIT_DURATION:
#                 if quiz_index < len(quiz_list) - 1:
#                     quiz_index += 1
#                     char_index = 0
#                     wait_timer = 0
#                     typing_finished = False

#                     if answer_pred or not answer_pred:
#                         answer_pred = None
#                 else:
#                     game_over = True
                
#                 if logic_check_answer(answer_pred, answer_fact):
#                     score += 1  


#     elif game_over:
#         current_displayed_text = "จบการทดสอบแล้ว! เก่งมาก"

#     # --- 3. การวาดผล (Drawing) ---
#     screen.fill((30, 30, 30))
    
#     # วาดข้อความคำถาม
    
#     if not game_over:
#         text_pos = (win_w // 2, win_h // 2 - 100 * current_ratio)
#         text_tool.draw_text(screen, current_font, current_displayed_text, text_pos, color="white", center=True)

#     else:
#         text_pos = (win_w // 2, win_h // 2 - 20 * current_ratio)
#         text_tool.draw_text(screen, current_font, current_displayed_text, text_pos, color="white", center=True)


#     if typing_finished and not game_over:
#         text_tool.draw_text(screen, current_font_eng, f"({question_eng})", (win_w // 2, win_h // 2 - 20 * current_ratio_eng), color="lightblue", center=True)
#         text_tool.draw_text(screen, current_font_eng, f"{aws_text}", (win_w // 2, win_h // 2 + 40 * current_ratio_eng), color="yellow", center=True)
    
#     # วาดคำแนะนำ UI
#     hint_size = int(25 * current_ratio)
#     try:
#         hint_font = text_tool.font(FONT_PATH, hint_size)
#     except:
#         hint_font = pygame.font.SysFont("Arial", hint_size)

#     score_font = text_tool.font(FONT_PATH, int(80 * current_ratio))

#     if not game_over:
#         if typing_finished:
#             # แจ้งเวลานับถอยหลัง
#             remaining = max(0, WAIT_DURATION - wait_timer)
#             msg = f"ข้อถัดไปใน {remaining:.1f} วินาที (หรือกด N)"
#             text_tool.draw_text(screen, hint_font, msg, (win_w // 2, win_h // 2 + 100 * current_ratio), color="yellow", center=True)
#         else:
#             # แจ้งว่ากดข้ามได้ขณะพิมพ์
#             text_tool.draw_text(screen, hint_font, "กด N เพื่อข้ามการพิมพ์", (win_w // 2, win_h // 2 + 100 * current_ratio), color="gray", center=True)
#         score_msg = f"คะแนนของคุณ: {score} / {len(quiz_list)}"
#         text_tool.draw_text(screen, hint_font, score_msg, (20, 20 * current_ratio), color="lightgreen")
#     else:
#         # แสดงคะแนนเมื่อจบเกม
#         score_msg = f"คะแนนของคุณ: {score} / {len(quiz_list)}"
#         text_tool.draw_text(screen, score_font, score_msg, (win_w // 2, win_h // 2 + 80 * current_ratio), color="lightgreen", center=True)
    
    
    
#     pygame.display.flip()

# pygame.quit()
# sys.exit()

import pygame
import sys
from dataclasses import dataclass
from UI import Text
from manage_json import load_quiz

# -----------------------------
# Config
# -----------------------------
BASE_W, BASE_H = 1280, 720
FONT_PATH = "Fonts/TA_8bit/TA_8_bit.ttf"

TYPE_SPEED = 30
WAIT_DURATION = 2.0

KEY_TRUE = pygame.K_y
KEY_FALSE = pygame.K_n
KEY_FULLSCREEN = pygame.K_f


# -----------------------------
# Helpers
# -----------------------------
def safe_font(text_tool: Text, size: int, font_path: str = FONT_PATH):
    try:
        return text_tool.font(font_path, size)
    except:
        return pygame.font.SysFont("Arial", size)

def get_ratio(w, h):
    return min(w / BASE_W, h / BASE_H)

def make_fonts(text_tool: Text, w, h):
    r = get_ratio(w, h)
    font_th = safe_font(text_tool, max(12, int(88 * r)))
    font_en = safe_font(text_tool, max(12, int(48 * r)))
    font_hint = safe_font(text_tool, max(12, int(25 * r)))
    font_score_big = safe_font(text_tool, max(12, int(80 * r)))
    return r, font_th, font_en, font_hint, font_score_big

def typewriter_step(text: str, index: float, speed: float, dt: float):
    if index < len(text):
        index = min(len(text), index + speed * dt)
        finished = False
    else:
        finished = True
    return index, text[: int(index)], finished

def parse_question(raw: str):
    # รอง đảm กรณีไม่มีวงเล็บ
    if "(" in raw and ")" in raw:
        left, right = raw.split("(", 1)
        th = left.strip()
        en = right.replace(")", "").strip()
        return th, en
    return raw.strip(), ""


# -----------------------------
# Game State
# -----------------------------
@dataclass
class QuizState:
    quiz_list: list
    quiz_index: int = 0
    score: int = 0

    # typing
    char_index: float = 0.0
    displayed_th: str = ""
    typing_finished: bool = False

    # timing
    wait_timer: float = 0.0

    # current question cache
    question_th: str = ""
    question_en: str = ""
    answer_text: str = ""
    answer_fact: bool = False

    # answer
    answer_pred: bool | None = None  # None = ไม่ตอบ
    answered_this_question: bool = False  # กันการคิดคะแนนซ้ำ

    game_over: bool = False


def load_current_question(state: QuizState):
    item = state.quiz_list[state.quiz_index]
    raw_q = item.get("คำถาม", "")
    state.question_th, state.question_en = parse_question(raw_q)
    state.answer_text = item.get("คำตอบ", "")
    state.answer_fact = item.get("เฉลย", False)

def reset_for_question(state: QuizState):
    state.char_index = 0.0
    state.displayed_th = ""
    state.typing_finished = False
    state.wait_timer = 0.0
    state.answer_pred = None
    state.answered_this_question = False
    load_current_question(state)

def go_next_question(state: QuizState):
    if state.quiz_index < len(state.quiz_list) - 1:
        state.quiz_index += 1
        reset_for_question(state)
    else:
        state.game_over = True

def submit_answer(state: QuizState, pred: bool):
    # ให้ตอบได้ครั้งเดียวต่อข้อ
    if state.game_over or state.answered_this_question:
        return
    state.answer_pred = pred
    state.answered_this_question = True
    if state.answer_pred == state.answer_fact:
        state.score += 1
    go_next_question(state)

def update_typing_and_timer(state: QuizState, dt: float):
    if state.game_over:
        return

    # typing
    state.char_index, state.displayed_th, state.typing_finished = typewriter_step(
        state.question_th, state.char_index, TYPE_SPEED, dt
    )

    # auto-next หลังพิมพ์เสร็จครบเวลา (ถ้ายังไม่ตอบ)
    if state.typing_finished:
        state.wait_timer += dt
        if state.wait_timer >= WAIT_DURATION:
            # ไม่ตอบ = ไม่ได้คะแนน และไปข้อถัดไป
            go_next_question(state)


# -----------------------------
# Main
# -----------------------------
pygame.init()
text_tool = Text()

screen = pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)
pygame.display.set_caption("English Quiz - Time & Key Control")
clock = pygame.time.Clock()

quiz_list = load_quiz("json/quiz.json")
state = QuizState(quiz_list=quiz_list)
reset_for_question(state)

fullscreen = False
running = True

while running:
    dt = clock.tick(60) / 1000.0
    win_w, win_h = screen.get_size()
    ratio, font_th, font_en, font_hint, font_score_big = make_fonts(text_tool, win_w, win_h)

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

            if event.key == KEY_TRUE:
                submit_answer(state, True)

            elif event.key == KEY_FALSE:
                submit_answer(state, False)

    # -----------------------------
    # Update
    # -----------------------------
    if not state.game_over:
        update_typing_and_timer(state, dt)

    # -----------------------------
    # Draw
    # -----------------------------
    screen.fill((30, 30, 30))

    if state.game_over:
        msg = "จบการทดสอบแล้ว! เก่งมาก"
        text_tool.draw_text(screen, font_th, msg, (win_w // 2, int(win_h * 0.45)), color="white", center=True)

        score_msg = f"คะแนนของคุณ: {state.score} / {len(state.quiz_list)}"
        text_tool.draw_text(screen, font_score_big, score_msg, (win_w // 2, int(win_h * 0.60)), color="lightgreen", center=True)

    else:
        # คำถามไทย (พิมพ์ทีละตัว)
        text_tool.draw_text(
            screen, font_th, state.displayed_th,
            (win_w // 2, int(win_h * 0.40)),
            color="white", center=True
        )

        # เมื่อพิมพ์จบ แสดงอังกฤษ + เฉลย/คำตอบประกอบ
        if state.typing_finished:
            if state.question_en:
                text_tool.draw_text(
                    screen, font_en, f"({state.question_en})",
                    (win_w // 2, int(win_h * 0.50)),
                    color="lightblue", center=True
                )

            if state.answer_text:
                text_tool.draw_text(
                    screen, font_en, f"{state.answer_text}",
                    (win_w // 2, int(win_h * 0.58)),
                    color="yellow", center=True
                )

            remaining = max(0.0, WAIT_DURATION - state.wait_timer)
            hint = f"ข้อถัดไปใน {remaining:.1f} วินาที | ตอบ: กด Y (ใช่) / N (ไม่ใช่)"
            text_tool.draw_text(screen, font_hint, hint, (win_w // 2, int(win_h * 0.70)), color="yellow", center=True)
        else:
            hint = "ตอบได้ทันที: กด Y (ใช่) / N (ไม่ใช่)"
            text_tool.draw_text(screen, font_hint, hint, (win_w // 2, int(win_h * 0.70)), color="gray", center=True)

        score_msg = f"คะแนนของคุณ: {state.score} / {len(state.quiz_list)}"
        text_tool.draw_text(screen, font_hint, score_msg, (20, int(20 * ratio)), color="lightgreen")

    pygame.display.flip()

pygame.quit()
sys.exit()
