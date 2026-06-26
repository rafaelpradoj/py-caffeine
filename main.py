import pygame
import sys
from menu import tela_menu
from jogo import loop_jogo

# Este bloco garante que o script só seja executado se for chamado diretamente
if __name__ == "__main__":
    
    # Define o estado de inicialização. O game sempre começa abrindo o menu principal
    estado_geral = "menu" 
    
    # MÁQUINA DE ESTADOS DO COMPONENTE PRINCIPAL
    '''
        Criei uma estrutura cíclica de gerenciamento de telas baseada em retorno de strings. Em vez de fechar o jogo a cada tela, o loop continua rodando e alternando os módulos dinamicamente de acordo com as ações de clique ou teclado do usuário
    '''
    while estado_geral != "sair":
        if estado_geral == "menu":
            estado_geral = tela_menu()
        elif estado_geral == "jogar":
            estado_geral = loop_jogo()
            
    pygame.quit()
    sys.exit()