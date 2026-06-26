import pygame
import random
from config import janela, LARGURA, ALTURA, PRETO, BRANCO, VERDE, fonte_titulo, fonte_texto
from menu import desenhar_botao

# Função principal do loop da gameplay. Controla a lógica do personagem, geração de objetos, colisões e pontuação.
def loop_jogo():
    rodando = True
    relogio = pygame.time.Clock() # Gerencia a taxa de quadros (FPS)
    
    
    # CARREGAMENTO DOS RECURSOS VISUAIS (IMAGES)
    # Importei o background e os elementros gráficos usando caminhos relativos do módulo config
    imagem_fundo = pygame.image.load("images/fundo.png").convert()
    imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA, ALTURA))
    
    # Faz o boneco mexer as pernas
    img1 = pygame.image.load("images/programador1.png").convert_alpha()
    img1 = pygame.transform.scale(img1, (60, 60))
    img2 = pygame.image.load("images/programador2.png").convert_alpha()
    img2 = pygame.transform.scale(img2, (60, 60))
    imagens_andar = [img1, img2]
    
    imagem_cafe = pygame.image.load("images/cafe.png").convert_alpha()
    imagem_cafe = pygame.transform.scale(imagem_cafe, (40, 40))
    
    imagem_bug = pygame.image.load("images/bug.png").convert_alpha()
    imagem_bug = pygame.transform.scale(imagem_bug, (40, 40))
    
    # CARREGAMENTO DOS EFEITOS SONOROS E MÚSICA DE FUNDO
    som_coleta = pygame.mixer.Sound("songs/coleta.mp3")
    som_coleta.set_volume(0.5) 
    som_bug = pygame.mixer.Sound("songs/bug.mp3")
    som_bug.set_volume(0.5)
    
    # Inicializa a música do jogo loop contínuo
    pygame.mixer.music.load("songs/intro.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)
    
    # ESTADO E VARIÁVEIS DO JOGADOR
    jogador_x = LARGURA // 2 - 30 
    jogador_y = ALTURA - 100
    velocidade_jogador = 10
    
    # Controle para a troca de frames da animação
    frame_atual = 0
    contador_animacao = 0
    virado_esquerda = False
    
    
    # REGRAS DO JOGO E CONTROLE DE PONTOS
    pontos = 0
    vidas = 3
    cafes_perdidos = 0
    ganhou = False
    perdeu = False
    
    # Gerencia os múltiplos objetos caindo na tela
    cafes = []
    bugs = []
    tempo_novo_cafe = 0
    tempo_novo_bug = 0
    
    # CICLO DO GAME LOOP
    while rodando:
        janela.blit(imagem_fundo, (0, 0)) # Redesenha o fundo a cada frame
        mx, my = pygame.mouse.get_pos()  # Captura coordenadas do mouse para os botões
        
        if ganhou or perdeu:
            pygame.mixer.music.stop() # Interrompe a trilha sonora ao acabar jogo
            pygame.draw.rect(janela, PRETO, (LARGURA//2 - 250, ALTURA//2 - 120, 500, 240))
            
            if ganhou:
                texto_fim = fonte_titulo.render("VOCÊ VENCEU!", True, VERDE)
            else:
                texto_fim = fonte_titulo.render("GAME OVER!", True, (255, 0, 0))
                
            janela.blit(texto_fim, (LARGURA//2 - texto_fim.get_width()//2, ALTURA//2 - 80))
            
            # Botão interativo de voltar pro menu inicial
            btn_voltar_menu = desenhar_botao("Voltar ao Menu", LARGURA//2 - 120, ALTURA//2 + 20, 240, 50, PRETO, BRANCO)
            pygame.display.flip()
            
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    return "sair"
                if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    if btn_voltar_menu.collidepoint((mx, my)):
                        return "menu" 
            continue

        # CAPTURA DE EVENTOS DE SAÍDA E DESISTÊNCIA
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "menu" # ESC funciona como botão de voltar no meio do jogo
        
        # CONTROLE DE MOVIMENTAÇÃO LATERAL CONTINUA
        teclas = pygame.key.get_pressed()
        andando = False
        if teclas[pygame.K_LEFT]:
            jogador_x -= velocidade_jogador
            virado_esquerda = True
            andando = True
        if teclas[pygame.K_RIGHT]:
            jogador_x += velocidade_jogador
            virado_esquerda = False
            andando = True
            
        # Limita a borda do jogo
        if jogador_x < 0: 
            jogador_x = 0 
        elif jogador_x > LARGURA - 60: 
            jogador_x = LARGURA - 60 
            
        # GERENCIADOR DA ANIMAÇÃO DE CAMINHADA
        if andando:
            contador_animacao += 1
            if contador_animacao >= 8: # Frequência de atualização das pernas
                frame_atual = (frame_atual + 1) % 2
                contador_animacao = 0
        else:
            frame_atual = 0 # Postura estática quando solta os controles
            
        # FLUXO E INSTANCIAÇÃO DE NOVOS ITENS
        tempo_novo_cafe += 1
        tempo_novo_bug += 1
        
        # Sorteia posições horizontais e velocidades aleatórias de queda
        if tempo_novo_cafe > 45: 
            cafes.append({"x": random.randint(0, LARGURA - 40), "y": -40, "velocidade": random.randint(2, 4)})
            tempo_novo_cafe = 0
        if tempo_novo_bug > 70: 
            bugs.append({"x": random.randint(0, LARGURA - 40), "y": -40, "velocidade": random.randint(3, 5)})
            tempo_novo_bug = 0

        # Criação da máscara de colisão do jogador
        rect_jogador = pygame.Rect(jogador_x, jogador_y, 60, 60)
        
        # PROCESSO DE COLISÕES - CAFÉS
        for cafe in cafes[:]:
            cafe["y"] += cafe["velocidade"]
            rect_cafe = pygame.Rect(cafe["x"], cafe["y"], 40, 40)
            
            # Verifica colisão direta jogador + café
            if rect_jogador.colliderect(rect_cafe):
                pontos += 1
                som_coleta.play() 
                cafes.remove(cafe)
                if pontos >= 20: 
                    ganhou = True
            # Contabiliza itens que saíram pelo limite inferior da tela
            elif cafe["y"] > ALTURA:
                cafes_perdidos += 1
                cafes.remove(cafe)
                if cafes_perdidos >= 5: 
                    perdeu = True
            else:
                janela.blit(imagem_cafe, (cafe["x"], cafe["y"]))

        # PROCESSAMENTO DE COLISÕES - BUGS (OBSTÁCULOS)
        for bug in bugs[:]:
            bug["y"] += bug["velocidade"]
            rect_bug = pygame.Rect(bug["x"], bug["y"], 40, 40)
            
            if rect_jogador.colliderect(rect_bug):
                som_bug.play() 
                vidas -= 1
                bugs.remove(bug)
                if vidas <= 0: 
                    perdeu = True
            elif bug["y"] > ALTURA:
                bugs.remove(bug)
            else:
                janela.blit(imagem_bug, (bug["x"], bug["y"]))

        # RENDERIZAÇÃO DO PERSONAGEM
        imagem_a_desenhar = imagens_andar[frame_atual]
        if virado_esquerda:
            imagem_a_desenhar = pygame.transform.flip(imagem_a_desenhar, True, False)
        janela.blit(imagem_a_desenhar, (jogador_x, jogador_y))
        
        # INTERFACE GRÁFICA
        pygame.draw.rect(janela, PRETO, (10, 10, 180, 120)) 
        texto_pontos = fonte_texto.render(f"Cafes: {pontos}/20", True, BRANCO)
        texto_vidas = fonte_texto.render(f"Vidas: {vidas}", True, (255, 100, 100))
        texto_perdidos = fonte_texto.render(f"Perdidos: {cafes_perdidos}/5", True, (255, 150, 0))
        
        janela.blit(texto_pontos, (20, 20))
        janela.blit(texto_vidas, (20, 60))
        janela.blit(texto_perdidos, (20, 100))
        
        pygame.display.flip() # Desenha tudo na tela atualizada
        relogio.tick(60) # Fixa a taxa de atualização em 60 FPS