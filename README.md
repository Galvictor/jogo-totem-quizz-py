# Totem Quiz - Jogo de Quiz Interativo

Um jogo de quiz interativo com interface vertical otimizada para totens e dispositivos móveis, com sistema completo de vídeo e áudio sincronizados.

## 🎮 Características

-   **Tela Vertical**: 540x960 pixels (formato 9:16)
-   **Vídeo de Fundo**: Loop automático com FPS real detectado
-   **Vídeo de Introdução**: Reprodução única com áudio sincronizado
-   **Botão Customizado**: Botão PNG personalizado com efeitos visuais
-   **Interface Responsiva**: Adaptada para diferentes resoluções
-   **Efeitos Visuais**: Animações de hover e clique
-   **Sistema de Áudio**: Áudio sincronizado com vídeo
-   **FPS Automático**: Detecta e usa a velocidade real de cada vídeo
-   **Transições Suaves**: Navegação entre telas com áudio sincronizado

## 📁 Estrutura do Projeto

```
jogo_totem_quizz_py/
├── main.py                    # Arquivo principal do jogo
├── requirements.txt           # Dependências do projeto
├── README.md                 # Este arquivo
├── .gitignore                # Arquivos ignorados pelo Git
├── extract_audio_simple.py   # Script para extrair áudio dos vídeos
└── assets/
    ├── images/
    │   ├── botao-jogar.png   # Botão customizado PNG
    │   └── capa.png          # Imagem de capa/fallback
    └── videos/
        ├── intro.mp4         # Vídeo de introdução
        ├── intro.mp3         # Áudio da introdução
        ├── loop.mp4          # Vídeo de fundo em loop
        └── loop.mp3          # Áudio de fundo em loop
```

## 🚀 Instalação

1. **Instalar Python** (versão 3.7 ou superior)
2. **Criar ambiente virtual** (recomendado):
    ```bash
    python -m venv .venv
    ```
3. **Ativar ambiente virtual**:
    - **Windows**: `.venv\Scripts\activate`
    - **Linux/Mac**: `source .venv/bin/activate`
4. **Instalar dependências**:
    ```bash
    pip install -r requirements.txt
    ```

## 🎯 Como Executar

```bash
# Ativar ambiente virtual (se necessário)
.venv\Scripts\activate  # Windows
# ou
source .venv/bin/activate  # Linux/Mac

# Executar o jogo
python main.py
```

## 🎮 Controles

-   **Mouse**: Navegação e clique no botão
-   **Clique no botão JOGAR**: Inicia vídeo de introdução
-   **Fim da introdução**: Volta automaticamente para menu inicial
-   **Fechar janela**: Sai do jogo

## ✨ Funcionalidades Implementadas

-   ✅ **Tela vertical 540x960 pixels**
-   ✅ **Vídeo de fundo em loop** com FPS real detectado
-   ✅ **Vídeo de introdução** com áudio sincronizado
-   ✅ **Botão customizado PNG** com efeitos visuais
-   ✅ **Sistema de áudio completo** e sincronizado
-   ✅ **FPS automático** para velocidade correta dos vídeos
-   ✅ **Transições suaves** entre telas
-   ✅ **Interface responsiva** e moderna
-   ✅ **Estrutura modular** para expansão futura
-   ✅ **Fallback inteligente** (imagem se vídeo falhar)
-   ✅ **Ambiente virtual configurado**
-   ✅ **Gitignore configurado**
-   ✅ **Script de extração de áudio**

## 🔧 Tecnologias Utilizadas

-   **Python 3.7+**
-   **Pygame 2.6.1+** - Framework de jogos
-   **OpenCV 4.8+** - Reprodução de vídeo com FPS real
-   **NumPy 1.24+** - Processamento de arrays
-   **MoviePy 1.0.3** - Extração de áudio de vídeos
-   **Pathlib** - Manipulação de arquivos

## 📋 Dependências

```
pygame>=2.6.1
opencv-python>=4.8.0
numpy>=1.24.0
moviepy>=1.0.3
pathlib
```

## 🎨 Personalização

### Botão Customizado

-   **Arquivo**: `assets/images/botao-jogar.png`
-   **Tamanho**: Redimensionado automaticamente para 220x80 pixels
-   **Efeitos**: Hover e clique com animações suaves

### Vídeo de Fundo (Loop)

-   **Arquivo**: `assets/videos/loop.mp4`
-   **Áudio**: `assets/videos/loop.mp3`
-   **Comportamento**: Loop automático infinito
-   **FPS**: Detectado automaticamente para velocidade correta
-   **Fallback**: Usa `capa.png` se vídeo não estiver disponível

### Vídeo de Introdução

-   **Arquivo**: `assets/videos/intro.mp4`
-   **Áudio**: `assets/videos/intro.mp3`
-   **Comportamento**: Reprodução única
-   **FPS**: Detectado automaticamente para velocidade correta
-   **Transição**: Volta automaticamente para menu inicial

## 🎵 Sistema de Áudio

### Características

-   **Sincronização perfeita**: Áudio e vídeo sempre alinhados
-   **Troca automática**: Muda áudio junto com mudança de tela
-   **Formato suportado**: MP3, WAV, OGG
-   **Controle de volume**: Sistema integrado de gerenciamento

### Como funciona

1. **Menu Inicial**: `loop.mp3` em loop contínuo
2. **Clique JOGAR**: Para `loop.mp3`, inicia `intro.mp3`
3. **Fim da Intro**: Para `intro.mp3`, volta para `loop.mp3` em loop
4. **Sincronização**: Áudio inicia exatamente quando vídeo começa

## 🔧 Extração de Áudio

### Script Automático

```bash
# Extrair áudio de todos os vídeos .mp4
python extract_audio_simple.py
```

### Funcionalidades

-   **Detecção automática**: Encontra todos os vídeos na pasta
-   **Múltiplos métodos**: Tenta ffmpeg primeiro, depois MoviePy
-   **Formato MP3**: Converte para formato compatível com Pygame
-   **Verificação**: Não sobrescreve arquivos existentes

## 🚧 Próximos Passos

-   [ ] **Sistema de Quiz**: Implementar perguntas e respostas
-   [ ] **Sons e Música**: Adicionar áudio de interface
-   [ ] **Sistema de Pontuação**: Controle de score
-   [ ] **Múltiplas Telas**: Navegação entre diferentes estados
-   [ ] **Banco de Questões**: Base de dados de perguntas
-   [ ] **Configurações**: Opções personalizáveis (volume, FPS)
-   [ ] **Salvamento**: Persistência de dados
-   [ ] **Efeitos Visuais**: Transições entre telas

## 🐛 Solução de Problemas

### Vídeo não reproduz

-   Verifique se o arquivo `.mp4` existe em `assets/videos/`
-   O jogo usará automaticamente `capa.png` como fallback
-   Verifique se o OpenCV está instalado corretamente

### Áudio não sincronizado

-   Execute `python extract_audio_simple.py` para extrair áudio
-   Verifique se os arquivos `.mp3` existem com os mesmos nomes dos vídeos
-   Certifique-se de que o pygame.mixer está funcionando

### FPS lento ou rápido

-   O sistema detecta automaticamente o FPS real de cada vídeo
-   Verifique se os vídeos não estão corrompidos
-   O FPS é exibido no console ao iniciar o jogo

### Erro de dependências

-   Certifique-se de que o ambiente virtual está ativo
-   Execute `pip install -r requirements.txt`
-   Verifique a compatibilidade do Python (3.7+)

## 📝 Desenvolvimento

### Estrutura do Código

-   **VideoBackground**: Classe para gerenciar vídeo de fundo em loop
-   **VideoIntro**: Classe para gerenciar vídeo de introdução
-   **AudioManager**: Sistema completo de gerenciamento de áudio
-   **Sistema de Estados**: Controle de navegação entre telas
-   **Funções auxiliares**: Criação de botões e efeitos visuais

### Adicionando Novas Funcionalidades

-   **Modular**: O código está estruturado de forma modular
-   **Estados**: Sistema de estados preparado para expansão
-   **Vídeos**: Fácil adição de novos vídeos e áudios
-   **Telas**: Novas telas podem ser adicionadas facilmente

### Otimizações Implementadas

-   **FPS Real**: Detecta e usa FPS nativo de cada vídeo
-   **Sincronização**: Áudio e vídeo perfeitamente alinhados
-   **Performance**: Redimensionamento eficiente de frames
-   **Memória**: Gerenciamento inteligente de recursos

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

Para suporte ou dúvidas:

-   Abra uma issue no repositório
-   Entre em contato com a equipe de desenvolvimento
-   Consulte a seção de solução de problemas acima

---

**Desenvolvido com ❤️ para totens interativos e dispositivos móveis**

### 🎉 **Status Atual: COMPLETO E FUNCIONAL!**

O jogo está totalmente funcional com:

-   ✅ Vídeo e áudio sincronizados
-   ✅ FPS real detectado automaticamente
-   ✅ Sistema de navegação entre telas
-   ✅ Interface responsiva e moderna
-   ✅ Scripts de automação para áudio
