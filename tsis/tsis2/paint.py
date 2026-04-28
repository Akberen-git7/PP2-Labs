import pygame
import datetime
import math
from tools import flood_fill

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Akberen's Advanced Paint - TSIS 2")
    
    
    canvas = pygame.Surface((800, 600))
    canvas.fill((255, 255, 255)) 
    
    clock = pygame.time.Clock()
    
    
    color = (0, 0, 255) 
    thickness = 2      
    tool = 'pencil'    
    
    
    prev_pos = None
    start_pos = None
    
    
    font = pygame.font.SysFont("Arial", 24)
    typing = False
    text_buffer = ""
    text_pos = (0, 0)

    while True:
       
        screen.fill((200, 200, 200))
        screen.blit(canvas, (0, 0))
        
        curr_mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            
            if event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_1: thickness = 2
                elif event.key == pygame.K_2: thickness = 5
                elif event.key == pygame.K_3: thickness = 10
                
                
                elif event.key == pygame.K_p: tool = 'pencil'
                elif event.key == pygame.K_l: tool = 'line'
                elif event.key == pygame.K_r: tool = 'rect'
                elif event.key == pygame.K_c: tool = 'circle'
                elif event.key == pygame.K_f: tool = 'fill'
                elif event.key == pygame.K_t: tool = 'text'
                elif event.key == pygame.K_e: tool = 'eraser'

                
                elif event.key == pygame.K_g: color = (0, 255, 0)
                elif event.key == pygame.K_b: color = (0, 0, 255)
                elif event.key == pygame.K_s: color = (255, 0, 0) # Red

                
                if (event.mod & pygame.KMOD_CTRL) and event.key == pygame.K_s:
                    filename = datetime.datetime.now().strftime("paint_%Y%m%d_%H%M%S.png")
                    pygame.image.save(canvas, filename)
                    print(f"Изображение сохранено: {filename}")

                
                if typing:
                    if event.key == pygame.K_RETURN:
                        txt_img = font.render(text_buffer, True, color)
                        canvas.blit(txt_img, text_pos)
                        typing = False
                        text_buffer = ""
                    elif event.key == pygame.K_ESCAPE:
                        typing = False
                        text_buffer = ""
                    elif event.key == pygame.K_BACKSPACE:
                        text_buffer = text_buffer[:-1]
                    else:
                        text_buffer += event.unicode

            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if tool == 'fill':
                    flood_fill(canvas, event.pos[0], event.pos[1], color)
                elif tool == 'text':
                    typing = True
                    text_pos = event.pos
                    text_buffer = ""
                elif tool in ['line', 'rect', 'circle']:
                    start_pos = event.pos
                
            if event.type == pygame.MOUSEBUTTONUP:
                
                if start_pos:
                    if tool == 'line':
                        pygame.draw.line(canvas, color, start_pos, event.pos, thickness)
                    elif tool == 'rect':
                        width = event.pos[0] - start_pos[0]
                        height = event.pos[1] - start_pos[1]
                        pygame.draw.rect(canvas, color, (start_pos[0], start_pos[1], width, height), thickness)
                    elif tool == 'circle':
                        rad = int(math.hypot(event.pos[0] - start_pos[0], event.pos[1] - start_pos[1]))
                        pygame.draw.circle(canvas, color, start_pos, rad, thickness)
                    start_pos = None

        
        if pygame.mouse.get_pressed()[0]:
            if tool == 'pencil':
                if prev_pos:
                    pygame.draw.line(canvas, color, prev_pos, curr_mouse_pos, thickness)
                prev_pos = curr_mouse_pos
            elif tool == 'eraser':
                if prev_pos:
                    pygame.draw.line(canvas, (255, 255, 255), prev_pos, curr_mouse_pos, thickness * 2)
                prev_pos = curr_mouse_pos
        else:
            prev_pos = None

        
        if start_pos:
            if tool == 'line':
                pygame.draw.line(screen, color, start_pos, curr_mouse_pos, thickness)
            elif tool == 'rect':
                w = curr_mouse_pos[0] - start_pos[0]
                h = curr_mouse_pos[1] - start_pos[1]
                pygame.draw.rect(screen, color, (start_pos[0], start_pos[1], w, h), thickness)
            elif tool == 'circle':
                r = int(math.hypot(curr_mouse_pos[0] - start_pos[0], curr_mouse_pos[1] - start_pos[1]))
                pygame.draw.circle(screen, color, start_pos, r, thickness)

        
        if typing:
            temp_txt = font.render(text_buffer + "|", True, color)
            screen.blit(temp_txt, text_pos)

        
        info = font.render(f"Tool: {tool} | Size: {thickness} | Color: {color}", True, (50, 50, 50))
        screen.blit(info, (10, 570))

        pygame.display.flip()
        clock.tick(120)

if __name__ == '__main__':
    main()