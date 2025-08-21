import pygame
import sys
import os
import cv2
import numpy as np
from pathlib import Path

# Inicializar o Pygame
pygame.init()

# Configurações da tela
SCREEN_WIDTH = 540
SCREEN_HEIGHT = 960
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
TRANSPARENT = (0, 0, 0, 0)

# Criar a tela
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("Totem Quiz - Tela Inicial")

# Obter o diretório atual
current_dir = Path(__file__).parent

# Classe para reproduzir vídeo em loop
class VideoBackground:
    def __init__(self, video_path, target_size):
        self.video_path = video_path
        self.target_size = target_size
        self.cap = None
        self.current_frame = None
        self.frame_count = 0
        self.fps = 30
        self.frame_delay = 1000 // self.fps  # Delay em milissegundos
        self.last_frame_time = 0
        
        # Tentar abrir o vídeo
        if self.video_path.exists():
            self.cap = cv2.VideoCapture(str(self.video_path))
            if self.cap.isOpened():
                print(f"Vídeo carregado: {self.video_path}")
                # Ler primeiro frame
                ret, frame = self.cap.read()
                if ret:
                    self.current_frame = self.convert_frame_to_pygame(frame)
                else:
                    print("Erro ao ler frame do vídeo")
            else:
                print("Erro ao abrir vídeo")
        else:
            print(f"Vídeo não encontrado: {self.video_path}")
    
    def convert_frame_to_pygame(self, cv2_frame):
        """Converte frame do OpenCV para formato Pygame"""
        # Converter BGR para RGB
        rgb_frame = cv2.cvtColor(cv2_frame, cv2.COLOR_BGR2RGB)
        # Redimensionar para o tamanho da tela
        resized_frame = cv2.resize(rgb_frame, self.target_size)
        # Converter para Pygame surface
        pygame_frame = pygame.surfarray.make_surface(resized_frame.swapaxes(0, 1))
        return pygame_frame
    
    def update(self, current_time):
        """Atualiza o frame do vídeo baseado no tempo"""
        if self.cap is None or not self.cap.isOpened():
            return None
        
        # Verificar se é hora de mudar o frame
        if current_time - self.last_frame_time >= self.frame_delay:
            ret, frame = self.cap.read()
            if ret:
                self.current_frame = self.convert_frame_to_pygame(frame)
                self.frame_count += 1
                self.last_frame_time = current_time
            else:
                # Reiniciar vídeo quando chegar ao fim
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = self.cap.read()
                if ret:
                    self.current_frame = self.convert_frame_to_pygame(frame)
                    self.frame_count = 0
                    self.last_frame_time = current_time
        
        return self.current_frame
    
    def get_current_frame(self):
        """Retorna o frame atual"""
        return self.current_frame
    
    def cleanup(self):
        """Libera recursos do vídeo"""
        if self.cap:
            self.cap.release()

# Inicializar vídeo de fundo
video_background = VideoBackground(
    current_dir / "assets" / "videos" / "loop.mp4", 
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# Fallback para imagem se vídeo não funcionar
fallback_image_path = current_dir / "assets" / "images" / "capa.png"
if fallback_image_path.exists():
    fallback_image = pygame.image.load(fallback_image_path)
    fallback_image = pygame.transform.scale(fallback_image, SCREEN_SIZE)
else:
    # Criar um fundo gradiente se não houver imagem
    fallback_image = pygame.Surface(SCREEN_SIZE)
    fallback_image.fill((25, 25, 112))  # Azul escuro

# Carregar o botão PNG
button_path = current_dir / "assets" / "images" / "botao-jogar.png"
if button_path.exists():
    button_image = pygame.image.load(button_path)
    # Redimensionar o botão para um tamanho apropriado
    button_size = (220, 80)
    button_image = pygame.transform.scale(button_image, button_size)
    print(f"Botão PNG carregado com sucesso: {button_path}")
else:
    print(f"Botão PNG não encontrado: {button_path}")
    # Criar botão padrão se não houver imagem
    button_size = (220, 80)
    button_image = pygame.Surface(button_size)
    button_image.fill((50, 205, 50))  # Verde
    pygame.draw.rect(button_image, (34, 139, 34), (0, 0, button_size[0], button_size[1]), 5)

# Posição do botão (centralizado)
button_rect = button_image.get_rect()
button_rect.centerx = SCREEN_WIDTH // 2
button_rect.centery = SCREEN_HEIGHT * 0.7

# Fonte para o título
try:
    title_font = pygame.font.Font(None, 56)
except:
    title_font = pygame.font.SysFont('arial', 56)

# Título do jogo com efeito de sombra
title_text = title_font.render("TOTEM QUIZ", True, WHITE)
title_shadow = title_font.render("TOTEM QUIZ", True, BLACK)
title_rect = title_text.get_rect()
title_rect.centerx = SCREEN_WIDTH // 2
title_rect.centery = SCREEN_HEIGHT * 0.2

# Variáveis para animação
button_hover = False
button_clicked = False

# Função para desenhar o botão com efeitos
def draw_button(surface, rect, image, hover=False, clicked=False):
    if hover:
        # Efeito de hover - botão mais brilhante
        hover_image = image.copy()
        hover_image.fill((50, 50, 50), special_flags=pygame.BLEND_SUB)
        surface.blit(hover_image, rect)
    elif clicked:
        # Efeito de clique - botão mais escuro
        click_image = image.copy()
        click_image.fill((100, 100, 100), special_flags=pygame.BLEND_SUB)
        surface.blit(click_image, rect)
    else:
        surface.blit(image, rect)

# Função principal do jogo
def main():
    global button_hover, button_clicked
    
    clock = pygame.time.Clock()
    running = True
    
    while running:
        current_time = pygame.time.get_ticks()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Clique esquerdo
                    if button_rect.collidepoint(event.pos):
                        button_clicked = True
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if button_clicked and button_rect.collidepoint(event.pos):
                        # Aqui você pode adicionar a lógica para iniciar o jogo
                        print("Jogo iniciado!")
                        # Por exemplo: iniciar_quiz()
                    button_clicked = False
            
            elif event.type == pygame.MOUSEMOTION:
                # Verificar se o mouse está sobre o botão
                button_hover = button_rect.collidepoint(event.pos)
        
        # Atualizar vídeo de fundo
        video_frame = video_background.update(current_time)
        
        # Desenhar o fundo (vídeo ou imagem de fallback)
        if video_frame is not None:
            screen.blit(video_frame, (0, 0))
        else:
            screen.blit(fallback_image, (0, 0))
        
        # Desenhar o título com sombra
        screen.blit(title_shadow, (title_rect.x + 3, title_rect.y + 3))
        screen.blit(title_text, title_rect)
        
        # Desenhar o botão
        draw_button(screen, button_rect, button_image, button_hover, button_clicked)
        
        # Atualizar a tela
        pygame.display.flip()
        
        # Controlar FPS
        clock.tick(60)
    
    # Limpar recursos
    video_background.cleanup()
    pygame.quit()
    sys.exit()

# Função para iniciar o quiz (placeholder)
def iniciar_quiz():
    print("Função do quiz será implementada aqui!")
    # Aqui você pode adicionar a lógica do jogo principal

if __name__ == "__main__":
    main()
