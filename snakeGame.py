import pygame
import random
import time

# Inicialização do Pygame
pygame.init()

# Definições de cores e dimensões
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (213, 50, 80)
VERDE = (0, 255, 0)
LARGURA, ALTURA = 600, 400
TAMANHO_BLOCO = 20

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption('Jogo da Cobrinha - Python')
relogio = pygame.time.Clock()

def jogo():
    fim_de_jogo = False
    perdeu = False

    # Posição inicial da cobra
    x, y = LARGURA / 2, ALTURA / 2
    velocidade_x, velocidade_y = 0, 0
    corpo_cobra = []
    comprimento_cobra = 1

    # Posição inicial da comida
    comida_x = round(random.randrange(0, LARGURA - TAMANHO_BLOCO) / 20.0) * 20.0
    comida_y = round(random.randrange(0, ALTURA - TAMANHO_BLOCO) / 20.0) * 20.0

    while not fim_de_jogo:
        while perdeu:
            tela.fill(PRETO)
            fonte = pygame.font.SysFont("arial", 25)
            msg = fonte.render("Você Perdeu! Q-Sair ou C-Jogar Novamente", True, VERMELHO)
            tela.blit(msg, [LARGURA / 6, ALTURA / 3])
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_q:
                        fim_de_jogo = True
                        perdeu = False
                    if evento.key == pygame.K_c:
                        jogo()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_de_jogo = True
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT and velocidade_x == 0:
                    velocidade_x = -TAMANHO_BLOCO
                    velocidade_y = 0
                elif evento.key == pygame.K_RIGHT and velocidade_x == 0:
                    velocidade_x = TAMANHO_BLOCO
                    velocidade_y = 0
                elif evento.key == pygame.K_UP and velocidade_y == 0:
                    velocidade_y = -TAMANHO_BLOCO
                    velocidade_x = 0
                elif evento.key == pygame.K_DOWN and velocidade_y == 0:
                    velocidade_y = TAMANHO_BLOCO
                    velocidade_x = 0

        # Verifica colisão com as bordas
        if x >= LARGURA or x < 0 or y >= ALTURA or y < 0:
            perdeu = True

        x += velocidade_x
        y += velocidade_y
        tela.fill(PRETO)

        # Desenha a comida
        pygame.draw.rect(tela, VERMELHO, [comida_x, comida_y, TAMANHO_BLOCO, TAMANHO_BLOCO])

        # Lógica do corpo da cobra
        cabeca = [x, y]
        corpo_cobra.append(cabeca)
        if len(corpo_cobra) > comprimento_cobra:
            del corpo_cobra[0]

        for segmento in corpo_cobra[:-1]:
            if segmento == cabeca:
                perdeu = True

        for segmento in corpo_cobra:
            pygame.draw.rect(tela, VERDE, [segmento[0], segmento[1], TAMANHO_BLOCO, TAMANHO_BLOCO])

        pygame.display.update()

        # Verifica se comeu a comida
        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, LARGURA - TAMANHO_BLOCO) / 20.0) * 20.0
            comida_y = round(random.randrange(0, ALTURA - TAMANHO_BLOCO) / 20.0) * 20.0
            comprimento_cobra += 1

        relogio.tick(15) # Velocidade do jogo

    pygame.quit()
    quit()

jogo()
