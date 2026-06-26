import pygame

# INICIALIZAÇÃO DOS MÓDULOS DO PYGAME
# Aqui eu inicializo o motor gráfico e o sistema de áudio (mixer)
pygame.init()
pygame.mixer.init()


# CONFIGURAÇÕES DE TELA E PALETA DE CORES
LARGURA, ALTURA = 800, 600
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)

# CRIAÇÃO DA JANELA PRINCIPAL E IDENTIFICAÇÃO DO JOGO
janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Coffee Catcher - Uninter ADS")


# SISTEMA DE FONTES DA INTERFACE
# Estou usando o SysFont(None) para carregar a fonte padrão do sistema do usuário
fonte_titulo = pygame.font.SysFont(None, 60)
fonte_texto = pygame.font.SysFont(None, 36)