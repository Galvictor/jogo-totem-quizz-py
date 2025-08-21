# Totem Quiz - Jogo de Quiz Interativo

Um jogo de quiz interativo com interface vertical otimizada para totens e dispositivos móveis.

## 🎮 Características

-   **Tela Vertical**: 540x960 pixels (formato 9:16)
-   **Vídeo de Fundo**: Loop automático de vídeo de fundo
-   **Botão Customizado**: Botão PNG personalizado com efeitos visuais
-   **Interface Responsiva**: Adaptada para diferentes resoluções
-   **Efeitos Visuais**: Animações de hover e clique
-   **Loop Automático**: Vídeo reinicia automaticamente

## 📁 Estrutura do Projeto

```
jogo_totem_quizz_py/
├── main.py              # Arquivo principal do jogo
├── requirements.txt     # Dependências do projeto
├── README.md           # Este arquivo
├── .gitignore          # Arquivos ignorados pelo Git
└── assets/
    ├── images/
    │   ├── botao-jogar.png    # Botão customizado PNG
    │   └── capa.png           # Imagem de capa/fallback
    └── videos/
        ├── intro.mp4          # Vídeo de introdução
        └── loop.mp4           # Vídeo em loop de fundo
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
-   **Clique no botão**: Inicia o jogo
-   **Fechar janela**: Sai do jogo

## ✨ Funcionalidades Implementadas

-   ✅ **Tela vertical 540x960 pixels**
-   ✅ **Vídeo em loop de fundo** (loop.mp4)
-   ✅ **Botão customizado PNG** (botao-jogar.png)
-   ✅ **Efeitos de hover e clique**
-   ✅ **Interface responsiva e moderna**
-   ✅ **Estrutura modular para expansão**
-   ✅ **Fallback inteligente** (imagem se vídeo falhar)
-   ✅ **Ambiente virtual configurado**
-   ✅ **Gitignore configurado**

## 🔧 Tecnologias Utilizadas

-   **Python 3.7+**
-   **Pygame 2.6.1+** - Framework de jogos
-   **OpenCV 4.8+** - Reprodução de vídeo
-   **NumPy 1.24+** - Processamento de arrays
-   **Pathlib** - Manipulação de arquivos

## 📋 Dependências

```
pygame>=2.6.1
opencv-python>=4.8.0
numpy>=1.24.0
pathlib
```

## 🎨 Personalização

### Botão Customizado

-   **Arquivo**: `assets/images/botao-jogar.png`
-   **Tamanho**: Redimensionado automaticamente para 220x80 pixels
-   **Efeitos**: Hover e clique com animações

### Vídeo de Fundo

-   **Arquivo**: `assets/videos/loop.mp4`
-   **Comportamento**: Loop automático infinito
-   **Fallback**: Usa `capa.png` se vídeo não estiver disponível

## 🚧 Próximos Passos

-   [ ] **Sistema de Quiz**: Implementar perguntas e respostas
-   [ ] **Sons e Música**: Adicionar áudio ao jogo
-   [ ] **Sistema de Pontuação**: Controle de score
-   [ ] **Múltiplas Telas**: Navegação entre diferentes estados
-   [ ] **Banco de Questões**: Base de dados de perguntas
-   [ ] **Configurações**: Opções personalizáveis
-   [ ] **Salvamento**: Persistência de dados

## 🐛 Solução de Problemas

### Vídeo não reproduz

-   Verifique se o arquivo `loop.mp4` existe em `assets/videos/`
-   O jogo usará automaticamente `capa.png` como fallback

### Botão não aparece

-   Verifique se o arquivo `botao-jogar.png` existe em `assets/images/`
-   O jogo criará um botão padrão se necessário

### Erro de dependências

-   Certifique-se de que o ambiente virtual está ativo
-   Execute `pip install -r requirements.txt`

## 📝 Desenvolvimento

### Estrutura do Código

-   **VideoBackground**: Classe para gerenciar vídeo de fundo
-   **Funções auxiliares**: Criação de botões e efeitos visuais
-   **Loop principal**: Gerenciamento de eventos e renderização

### Adicionando Novas Funcionalidades

-   O código está estruturado de forma modular
-   Novas telas podem ser adicionadas facilmente
-   Sistema de eventos preparado para expansão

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

---

**Desenvolvido com ❤️ para totens interativos e dispositivos móveis**
