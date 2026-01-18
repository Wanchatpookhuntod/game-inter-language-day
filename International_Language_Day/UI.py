import pygame

class Text:
    
    def font(self, font_path, size):
    
        return pygame.font.Font(font_path, size)

    def draw_text(self, screen, font, text, pos, color="white", center=False):
        """วาดข้อความลงหน้าจอ (เลือกได้ว่าจะให้จุด pos คือมุมซ้ายหรือกึ่งกลาง)"""
        surface = font.render(text, True, color)
        rect = surface.get_rect()

        if center:
            rect.center = pos
        else:
            rect.topleft = pos
            
        screen.blit(surface, rect)