#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para extrair áudio dos vídeos do jogo
"""

import os
from pathlib import Path
from moviepy.editor import VideoFileClip

def extract_audio_from_video(video_path, audio_path):
    """Extrai áudio de um vídeo e salva como MP3"""
    try:
        print(f"Extraindo áudio de: {video_path}")
        
        # Carregar o vídeo
        video = VideoFileClip(str(video_path))
        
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
        
        print(f"✅ Áudio extraído com sucesso: {audio_path}")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao extrair áudio de {video_path}: {e}")
        return False

def main():
    """Função principal para extrair áudio de todos os vídeos"""
    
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
        # Nome do arquivo de áudio (mesmo nome, extensão .mp3)
        audio_file = video_file.parent / f"{video_file.stem}.mp3"
        
        # Verificar se o áudio já existe
        if audio_file.exists():
            print(f"⚠️  Áudio já existe: {audio_file.name}")
            overwrite = input("Deseja sobrescrever? (s/N): ").lower().strip()
            if overwrite not in ['s', 'sim', 'y', 'yes']:
                print("Pulando...")
                continue
        
        # Extrair áudio
        if extract_audio_from_video(video_file, audio_file):
            success_count += 1
        
        print("-" * 30)
    
    print("=" * 50)
    print(f"✅ Extração concluída! {success_count}/{len(video_files)} arquivos processados")
    
    if success_count > 0:
        print("\n🎮 Agora seu jogo terá áudio!")
        print("Execute 'python main.py' para testar")

if __name__ == "__main__":
    main()
