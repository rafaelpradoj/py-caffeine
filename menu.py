import pygame
import sys
from config import janela, LARGURA, ALTURA, PRETO, BRANCO, VERDE, fonte_titulo, fonte_texto

def desenhar_botao(texto, x, y, largura, altura, cor_fundo, cor_texto):
    #Criei essa função pra centralizar o texto dentro de uma área retangular, evita repetição de código desnecessário

    # Cria a estrutura geométrica do botão e renderiza o preenchimento de fundo
    botao_rect = pygame.Rect(x, y, largura, altura)
    pygame.draw.rect(janela, cor_fundo, botao_rect)
    
    # Desenha um contorno sutil nas bordas para destacar o botão no cenário
    pygame.draw.rect(janela, BRANCO, botao_rect, 2) 
    
    # Renderiza e centraliza o texto em relação às coordenadas passadas
    txt = fonte_texto.render(texto, True, cor_texto)
    janela.blit(txt, (x + largura//2 - txt.get_width()//2, y + altura//2 - txt.get_height()//2))
    
    return botao_rect

def tela_menu():
    # Função pra controlar interface de entrada. Gerencia sub-telas de navegação e retorna próximo estado geral da aplicação.
    
    rodando_menu = True
    estado_menu = "principal"
    
    # Carrega a imagem de fundo temática da interface gráfica
    imagem_fundo = pygame.image.load("images/fundo.png").convert()
    imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA, ALTURA))
    
    # Executa a trilha sonora de introdução em loop contínuo
    pygame.mixer.music.load("songs/intro.mp3")
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play(-1)
    
    while rodando_menu:
        janela.blit(imagem_fundo, (0, 0)) # Atualiza o background
        mx, my = pygame.mouse.get_pos()  # Captura as coordenadas espaciais do cursor
        
        
        # FLUXO DA TELA INICIAL / PRINCIPAL
        if estado_menu == "principal":
            # Renderização do título do jogo
            titulo = fonte_titulo.render("Py-Caffeine", True, VERDE)
            pygame.draw.rect(janela, PRETO, (LARGURA//2 - 180, 80, 360, 80))
            janela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 100))
            
            # Os 4 botões de controle de fluxo
            btn_iniciar = desenhar_botao("Iniciar Jogo", LARGURA//2 - 100, 220, 200, 50, PRETO, BRANCO)
            btn_manual = desenhar_botao("Manual", LARGURA//2 - 100, 290, 200, 50, PRETO, BRANCO)
            btn_objetivo = desenhar_botao("Objetivo", LARGURA//2 - 100, 360, 200, 50, PRETO, BRANCO)
            btn_sair = desenhar_botao("Sair", LARGURA//2 - 100, 430, 200, 50, PRETO, (255, 100, 100))
            
            # Captura de cliques e eventos do mouse nesta tela
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    return "sair"
                if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    if btn_iniciar.collidepoint((mx, my)):
                        pygame.mixer.music.stop()
                        return "jogar"
                    if btn_manual.collidepoint((mx, my)):
                        estado_menu = "manual"
                    if btn_objetivo.collidepoint((mx, my)):
                        estado_menu = "objetivo"
                    if btn_sair.collidepoint((mx, my)):
                        return "sair"
                        
        # FLUXO DA SUB-TELA DO MANUAL
        elif estado_menu == "manual":
            # Painel centralizado escuro pra melhorar leitura
            pygame.draw.rect(janela, PRETO, (LARGURA//2 - 250, 100, 500, 300))
            texto1 = fonte_texto.render("MANUAL DO JOGADOR", True, VERDE)
            texto2 = fonte_texto.render("Use as setas ESQUERDA e DIREITA", True, BRANCO)
            texto3 = fonte_texto.render("para movimentar o programador.", True, BRANCO)
            
            janela.blit(texto1, (LARGURA//2 - texto1.get_width()//2, 130))
            janela.blit(texto2, (LARGURA//2 - texto2.get_width()//2, 200))
            janela.blit(texto3, (LARGURA//2 - texto3.get_width()//2, 240))
            
            btn_voltar = desenhar_botao("Voltar", LARGURA//2 - 100, 450, 200, 50, PRETO, BRANCO)
            
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    return "sair"
                if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    if btn_voltar.collidepoint((mx, my)):
                        estado_menu = "principal"
                        
        # FLUXO DA SUB-TELA DE OBJETIVOS / REGRAS
        elif estado_menu == "objetivo":
            # Painel 
            pygame.draw.rect(janela, PRETO, (LARGURA//2 - 270, 80, 540, 340))
            
            # Título da Sub-tela
            texto_titulo = fonte_texto.render("OBJETIVO", True, VERDE)
            janela.blit(texto_titulo, (LARGURA//2 - texto_titulo.get_width()//2, 100))
            
            # Frases do objetivo do jogo
            l1 = fonte_texto.render("O deploy é domingo e o sistema está instável!", True, BRANCO)
            l2 = fonte_texto.render("Ajude o dev a se manter acordado.", True, BRANCO)
            l3 = fonte_texto.render("Pegue 20 copos de café para vencer a noite.", True, VERDE)
            l4 = fonte_texto.render("Se perder 5 cafés, a fadiga vence (Game Over).", True, (255, 150, 0))
            l5 = fonte_texto.render("Cuidado com os BUGS: cada toque tira 1 vida!", True, (255, 100, 100))
            
            # Distribuição vertical espaçada
            janela.blit(l1, (LARGURA//2 - l1.get_width()//2, 160))
            janela.blit(l2, (LARGURA//2 - l2.get_width()//2, 195))
            janela.blit(l3, (LARGURA//2 - l3.get_width()//2, 240))
            janela.blit(l4, (LARGURA//2 - l4.get_width()//2, 280))
            janela.blit(l5, (LARGURA//2 - l5.get_width()//2, 320))
                        
            btn_voltar = desenhar_botao("Voltar", LARGURA//2 - 100, 450, 200, 50, PRETO, BRANCO)
            
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    return "sair"
                if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    if btn_voltar.collidepoint((mx, my)):
                        estado_menu = "principal"
        pygame.display.flip() # Envia as atualizações visuais do frame para o monitor