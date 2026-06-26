# Py-Caffeine ☕

O **Py-Caffeine** é uma demonstração de um jogo 2D desenvolvido em Python utilizando a biblioteca **Pygame**. Este projeto foi criado como parte prática da disciplina de Linguagem de Programação Aplicada, integrando o portfólio de desenvolvimento em Análise e Desenvolvimento de Sistemas (ADS).

## 📖 História e Objetivo

O *deploy* do sistema de produção está agendado para domingo à meia-noite e o código ainda apresenta instabilidades críticas. Para salvar o projeto a tempo, é necessário passar a noite em claro a programar. A única forma de manter o foco é absorvendo o máximo de cafeína possível!

* **Missão**: Coletar **20 copos de café** para vencer a noite e estabilizar o sistema.
* **Condição de Derrota**: Deixar **5 copos de café** caírem ao chão (a fadiga vence) ou perder as **3 vidas** ao colidir com os **BUGS**.

## 🎮 Controles do Jogo

Os comandos estão visíveis no menu principal:
* **SETAS LATERAIS (Esquerda / Direita)**: Movimentam o programador pelo cenário.
* **ESC (Durante o Jogo)**: Tecla de voltar, voltando ao menu principal.
* **MOUSE**: Utilizado para navegar e clicar nos botões interativos da interface.

## 🛠️ Arquitetura do Projeto

O código foi refatorado em módulos específicos para aplicar boas práticas de legibilidade e facilitar a manutenção:
* `main.py`: O maestro da aplicação. Gerencia o fluxo principal e a Máquina de Estados (alternância entre telas).
* `config.py`: Centraliza as inicializações, criação da janela e definições de paletas de cores e fontes.
* `menu.py`: Contém a lógica da interface gráfica e a sub-navegação do Manual e Objetivos.
* `jogo.py`: Ciclo do jogo (*Game Loop*), física de queda, colisões, efeitos sonoros e pontuação.

## 🚀 Como Executar

1. Certifique-se de que o Python está instalado. 
2. Instale as dependências do projeto:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o arquivo principal:
    ```bash
    python main.py
    ```

Desenvolvido por Rafael Jesus
