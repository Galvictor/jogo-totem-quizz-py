import pygame
import sys
import os
import cv2
import numpy as np
from pathlib import Path
import threading
import time

# Inicializar o Pygame
pygame.init()
pygame.mixer.init()

# Configurações da tela
SCREEN_WIDTH = 540
SCREEN_HEIGHT = 960
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
TRANSPARENT = (0, 0, 0, 0)

# Estados do jogo
MENU_INICIAL = "menu_inicial"
REPRODUZINDO_INTRO = "reproduzindo_intro"

# Criar a tela
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("Totem Quiz - Tela Inicial")

# Obter o diretório atual
current_dir = Path(__file__).parent

# Classe para gerenciar áudio
class AudioManager:
    def __init__(self):
        self.current_audio = None
        self.audio_thread = None
        
    def extract_and_play_audio(self, video_path, loop=False):
        """Extrai e reproduz o áudio de um vídeo"""
        try:
            # Verificar se o arquivo existe
            if not video_path.exists():
                print(f"Arquivo de vídeo não encontrado: {video_path}")
                return
            
            # Tentar usar pygame.mixer para reproduzir áudio
            # Pygame.mixer aceita alguns formatos de áudio diretamente
            audio_extensions = ['.mp3', '.wav', '.ogg']
            video_stem = video_path.stem
            
            # Procurar arquivo de áudio com o mesmo nome
            for ext in audio_extensions:
                audio_file = video_path.parent / f"{video_stem}{ext}"
                if audio_file.exists():
                    print(f"Reproduzindo áudio: {audio_file}")
                    pygame.mixer.music.load(str(audio_file))
                    loops = -1 if loop else 0
                    pygame.mixer.music.play(loops=loops)
                    return
            
            print(f"Áudio não encontrado para: {video_path}")
            print("Dica: Coloque um arquivo .mp3, .wav ou .ogg com o mesmo nome do vídeo na pasta")
            
        except Exception as e:
            print(f"Erro ao reproduzir áudio: {e}")
    
    def stop_audio(self):
        """Para a reprodução de áudio"""
        try:
            pygame.mixer.music.stop()
        except Exception as e:
            print(f"Erro ao parar áudio: {e}")
    
    def set_volume(self, volume):
        """Define o volume (0.0 a 1.0)"""
        try:
            pygame.mixer.music.set_volume(volume)
        except Exception as e:
            print(f"Erro ao definir volume: {e}")

# Inicializar gerenciador de áudio
audio_manager = AudioManager()

# Classe para reproduzir vídeo em loop
class VideoBackground:
    def __init__(self, video_path, target_size):
        self.video_path = video_path
        self.target_size = target_size
        self.cap = None
        self.current_frame = None
        self.frame_count = 0
        self.fps = 30  # FPS padrão
        self.frame_delay = 1000 // self.fps  # Delay em milissegundos
        self.last_frame_time = 0
        
        # Tentar abrir o vídeo
        if self.video_path.exists():
            self.cap = cv2.VideoCapture(str(self.video_path))
            if self.cap.isOpened():
                # Obter FPS real do vídeo
                video_fps = self.cap.get(cv2.CAP_PROP_FPS)
                if video_fps > 0:
                    self.fps = video_fps
                    self.frame_delay = 1000 / self.fps  # Delay em milissegundos (float)
                
                # Obter número total de frames
                self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
                
                print(f"Vídeo carregado: {self.video_path}")
                print(f"FPS do vídeo: {self.fps:.2f}")
                print(f"Total de frames: {self.total_frames}")
                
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
        
        # Calcular o frame atual baseado no tempo real
        frame_number = int((current_time / 1000.0) * self.fps) % self.total_frames
        
        # Mover para o frame correto
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        
        # Ler o frame
        ret, frame = self.cap.read()
        if ret:
            self.current_frame = self.convert_frame_to_pygame(frame)
            self.frame_count = frame_number
            self.last_frame_time = current_time
        
        return self.current_frame
    
    def get_current_frame(self):
        """Retorna o frame atual"""
        return self.current_frame
    
    def cleanup(self):
        """Libera recursos do vídeo"""
        if self.cap:
            self.cap.release()

# Classe para reproduzir vídeo de introdução (sem loop)
class VideoIntro:
    def __init__(self, video_path, target_size):
        self.video_path = video_path
        self.target_size = target_size
        self.cap = None
        self.current_frame = None
        self.frame_count = 0
        self.fps = 30  # FPS padrão
        self.frame_delay = 1000 / self.fps  # Delay em milissegundos
        self.last_frame_time = 0
        self.finished = False
        self.total_frames = 0
        self.start_time = 0
        
        # Tentar abrir o vídeo
        if self.video_path.exists():
            self.cap = cv2.VideoCapture(str(self.video_path))
            if self.cap.isOpened():
                # Obter FPS real do vídeo
                video_fps = self.cap.get(cv2.CAP_PROP_FPS)
                if video_fps > 0:
                    self.fps = video_fps
                    self.frame_delay = 1000 / self.fps  # Delay em milissegundos (float)
                
                # Obter número total de frames
                self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
                
                print(f"Vídeo de introdução carregado: {self.video_path}")
                print(f"FPS do vídeo de introdução: {self.fps:.2f}")
                print(f"Total de frames: {self.total_frames}")
                
                # Ler primeiro frame
                ret, frame = self.cap.read()
                if ret:
                    self.current_frame = self.convert_frame_to_pygame(frame)
                else:
                    print("Erro ao ler frame do vídeo de introdução")
            else:
                print("Erro ao abrir vídeo de introdução")
        else:
            print(f"Vídeo de introdução não encontrado: {self.video_path}")
    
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
        """Atualiza o frame do vídeo de introdução"""
        if self.cap is None or not self.cap.isOpened() or self.finished:
            return None
        
        # Calcular o frame atual baseado no tempo real desde o início
        elapsed_time = current_time - self.start_time
        frame_number = int((elapsed_time / 1000.0) * self.fps)
        
        # Verificar se o vídeo terminou
        if frame_number >= self.total_frames:
            self.finished = True
            print("Vídeo de introdução terminou")
            return None
        
        # Mover para o frame correto
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        
        # Ler o frame
        ret, frame = self.cap.read()
        if ret:
            self.current_frame = self.convert_frame_to_pygame(frame)
            self.frame_count = frame_number
            self.last_frame_time = current_time
        
        return self.current_frame
    
    def is_finished(self):
        """Verifica se o vídeo terminou"""
        return self.finished
    
    def reset(self):
        """Reinicia o vídeo de introdução"""
        if self.cap:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            self.finished = False
            self.frame_count = 0
            self.last_frame_time = 0
            self.start_time = pygame.time.get_ticks()  # Definir tempo de início
            # Ler primeiro frame
            ret, frame = self.cap.read()
            if ret:
                self.current_frame = self.convert_frame_to_pygame(frame)
    
    def cleanup(self):
        """Libera recursos do vídeo"""
        if self.cap:
            self.cap.release()

# Inicializar vídeo de fundo (loop)
video_background = VideoBackground(
    current_dir / "assets" / "videos" / "loop.mp4", 
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# Inicializar vídeo de introdução
video_intro = VideoIntro(
    current_dir / "assets" / "videos" / "intro.mp4",
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# Variáveis para controle de áudio
current_audio_file = None
audio_start_time = 0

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

# Função para desenhar a tela inicial
def draw_menu_inicial(screen, current_time):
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

# Função para desenhar a tela de introdução
def draw_intro_screen(screen, current_time):
    # Atualizar vídeo de introdução
    video_frame = video_intro.update(current_time)
    
    if video_frame is not None:
        # Desenhar o frame do vídeo de introdução
        screen.blit(video_frame, (0, 0))
    else:
        # Se não há frame, usar fundo preto
        screen.fill(BLACK)

# Função principal do jogo
def main():
    global button_hover, button_clicked, current_audio_file, audio_start_time
    
    clock = pygame.time.Clock()
    running = True
    current_state = MENU_INICIAL
    
    # Iniciar áudio do menu inicial
    audio_manager.extract_and_play_audio(
        current_dir / "assets" / "videos" / "loop.mp4", 
        loop=True
    )
    current_audio_file = "loop.mp4"
    audio_start_time = pygame.time.get_ticks()
    
    while running:
        current_time = pygame.time.get_ticks()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Clique esquerdo
                    if current_state == MENU_INICIAL and button_rect.collidepoint(event.pos):
                        button_clicked = True
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if current_state == MENU_INICIAL and button_clicked and button_rect.collidepoint(event.pos):
                        # Iniciar vídeo de introdução
                        print("Iniciando vídeo de introdução...")
                        current_state = REPRODUZINDO_INTRO
                        video_intro.reset()
                        
                        # Parar áudio do loop e iniciar áudio da introdução
                        audio_manager.stop_audio()
                        audio_manager.extract_and_play_audio(
                            current_dir / "assets" / "videos" / "intro.mp4", 
                            loop=False
                        )
                        current_audio_file = "intro.mp4"
                        audio_start_time = pygame.time.get_ticks()
                        
                        button_clicked = False
            
            elif event.type == pygame.MOUSEMOTION:
                # Verificar se o mouse está sobre o botão (apenas no menu inicial)
                if current_state == MENU_INICIAL:
                    button_hover = button_rect.collidepoint(event.pos)
        
        # Verificar se o vídeo de introdução terminou
        if current_state == REPRODUZINDO_INTRO and video_intro.is_finished():
            print("Voltando para o menu inicial...")
            current_state = MENU_INICIAL
            
            # Voltar ao áudio de loop
            audio_manager.stop_audio()
            audio_manager.extract_and_play_audio(
                current_dir / "assets" / "videos" / "loop.mp4", 
                loop=True
            )
            current_audio_file = "loop.mp4"
            audio_start_time = pygame.time.get_ticks()
        
        # Desenhar a tela apropriada baseada no estado atual
        if current_state == MENU_INICIAL:
            draw_menu_inicial(screen, current_time)
        elif current_state == REPRODUZINDO_INTRO:
            draw_intro_screen(screen, current_time)
        
        # Atualizar a tela
        pygame.display.flip()
        
        # Controlar FPS
        clock.tick(60)
    
    # Limpar recursos
    video_background.cleanup()
    video_intro.cleanup()
    pygame.quit()
    sys.exit()

# Função para iniciar o quiz (placeholder)
def iniciar_quiz():
    print("Função do quiz será implementada aqui!")
    # Aqui você pode adicionar a lógica do jogo principal

if __name__ == "__main__":
    main()
