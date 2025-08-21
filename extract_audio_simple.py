#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script simples para extrair áudio dos vídeos
"""

import os
import subprocess
from pathlib import Path

def extract_with_ffmpeg(video_path, audio_path):
    """Extrai áudio usando ffmpeg (se disponível)"""
    try:
        cmd = [
            'ffmpeg', 
            '-i', str(video_path),
            '-q:a', '0',
            '-map', 'a',
            str(audio_path),
            '-y'  # Sobrescrever arquivo se existir
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Áudio extraído com ffmpeg: {audio_path}")
            return True
        else:
            print(f"❌ Erro no ffmpeg: {result.stderr}")
            return False
            
    except FileNotFoundError:
        print("❌ ffmpeg não encontrado")
        return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def extract_with_moviepy(video_path, audio_path):
    """Extrai áudio usando moviepy"""
    try:
        # Importação dinâmica para evitar problemas
        import moviepy.editor as mp
        
        print(f"Extraindo áudio de: {video_path}")
        
        # Carregar o vídeo
        video = mp.VideoFileClip(str(video_path))
        
        # Verificar se o vídeo tem áudio
        if video.audio is None:
            print(f"⚠️  O vídeo {video_path.name} não contém áudio")
            video.close()
            return False
        
        # Extrair e salvar o áudio
        audio = video.audio
        audio.write_audiofile(str(audio_path), verbose=False, logger=None)
        
        # Fechar recursos
        audio.close()
        video.close()
        
        print(f"✅ Áudio extraído com MoviePy: {audio_path}")
        return True
        
    except ImportError:
        print("❌ MoviePy não disponível")
        return False
    except Exception as e:
        print(f"❌ Erro ao extrair áudio: {e}")
        return False

def main():
    """Função principal"""
    
    # Diretório dos vídeos
    video_dir = Path("assets/videos")
    
    if not video_dir.exists():
        print(f"❌ Diretório não encontrado: {video_dir}")
        return
    
    # Lista de vídeos para processar
    video_files = list(video_dir.glob("*.mp4"))
    
    if not video_files:
        print(f"❌ Nenhum arquivo .mp4 encontrado em: {video_dir}")
        return
    
    print("🎵 Extraindo áudio dos vídeos...")
    print("=" * 50)
    
    success_count = 0
    
    for video_file in video_files:
        print(f"\n📹 Processando: {video_file.name}")
        
        # Nome do arquivo de áudio
        audio_file = video_file.parent / f"{video_file.stem}.mp3"
        
        # Verificar se o áudio já existe
        if audio_file.exists():
            print(f"⚠️  Áudio já existe: {audio_file.name}")
            continue
        
        # Tentar extrair com ffmpeg primeiro, depois MoviePy
        success = False
        
        # Método 1: ffmpeg (mais rápido)
        if extract_with_ffmpeg(video_file, audio_file):
            success = True
        # Método 2: MoviePy (fallback)
        elif extract_with_moviepy(video_file, audio_file):
            success = True
        else:
            print(f"❌ Falha ao extrair áudio de: {video_file.name}")
        
        if success:
            success_count += 1
        
        print("-" * 30)
    
    print("=" * 50)
    print(f"✅ Extração concluída! {success_count}/{len(video_files)} arquivos processados")
    
    if success_count > 0:
        print("\n🎮 Agora seu jogo terá áudio!")
        print("Execute 'python main.py' para testar")
    else:
        print("\n💡 Dicas:")
        print("1. Instale ffmpeg: https://ffmpeg.org/download.html")
        print("2. Ou verifique se os vídeos têm áudio")

if __name__ == "__main__":
    main()
