import os
import time

def limpar_tela():
    if os.name == "nt":
        return os.system('cls')
    else:
        return os.system('clear')

def exibir_tabuleiro(tabuleiro_lista):

    print("=================================")
    print("II        JOGO DA VELHA        ||")
    print("=================================")

    print(f'|-----|-----|-----|')
    for posicao in range(9, 0, -3):
        
        print(f'|  {tabuleiro_lista[posicao - 3]}  |  {tabuleiro_lista[posicao - 2]}  |  {tabuleiro_lista[posicao - 1]}  |')
        print(f'|-----|-----|-----|')
        
def escolher_posicao(simbolo, tabuleiro_lista):

    while True:
        limpar_tela()
        
        exibir_tabuleiro(tabuleiro_lista)
        print(f"Vez do '{simbolo}'")

        try:
            escolha = int(input("Escolha uma posição de 1 a 9 e pressione 'Enter': "))
            
            if escolha <= 9 and escolha >= 1:
                escolha -= 1

                #verificar se o espaço está livre na posicao escolhida
                if (tabuleiro_lista[escolha] == 'X') or (tabuleiro_lista[escolha]) == 'O':
                        print("Posição já ocupada")
                        time.sleep(2)
            
                else:
                    return escolha, simbolo
                    
            else:
                print("Escolha uma posição entre 1 e 9")
        
        except:
            print("Escolha um número entre 1 e 9")
            exibir_tabuleiro(tabuleiro_lista)

def trocar_a_vez(simbolo_anterior):

    if simbolo_anterior == 'X':
        return 'O'
    else:
         return 'X'
    
def verificar_vitoria(tabuleiro_lista, simbolo):

    
    #verificação de vitorias horizontais
    for posicao in range(0, 9, 3):
        if tabuleiro_lista[posicao] == tabuleiro_lista[posicao + 1] == tabuleiro_lista[posicao + 2]:
            print(f"vitoria horizontal do '{simbolo}'")
            exibir_tabuleiro(tabuleiro_lista)
            return True
        
        
    for posicao in range(0, 3):

        #verificação de vitorias verticais
        if tabuleiro_lista[posicao] == tabuleiro_lista[posicao + 3] == tabuleiro_lista[posicao + 6]:
            print(f"vitoria vertical do '{simbolo}'")
            exibir_tabuleiro(tabuleiro_lista)
            return True
                
    #verificação de vitorias diagonais
    if tabuleiro_lista[0] == tabuleiro_lista[4] == tabuleiro_lista[8]:
        print(f"vitoria diagonal do '{simbolo}'")
        exibir_tabuleiro(tabuleiro_lista)
        return True

    elif tabuleiro_lista[2] == tabuleiro_lista[4] == tabuleiro_lista[6]:
        print(f"vitoria diagonal do '{simbolo}'")
        exibir_tabuleiro(tabuleiro_lista)
        return True

    else:
        return False
    
def verificar_velha(tabuleiro_lista):
    posicoes_ocupadas = 0

    for posicao in range(0, 9):
        if (tabuleiro_lista[posicao] == 'X' or 'O'):
            posicoes_ocupadas =+ 1
        else:
            pass

    if posicoes_ocupadas == 9:
        print("Deu velha!")
        return True
    else:
        return False


   
def game():

    tabuleiro_lista = ['1','2','3','4','5','6','7','8','9']
    simbolo_anterior = 'O'
    simbolo = 'X'
    vitoria = False
    velha = False
    
    
    while (vitoria == False):

        exibir_tabuleiro(tabuleiro_lista)
        posicao_escolhida, simbolo_anterior = escolher_posicao(simbolo, tabuleiro_lista)
        tabuleiro_lista[posicao_escolhida] = simbolo

        vitoria = verificar_vitoria(tabuleiro_lista, simbolo)
        velha = verificar_velha(tabuleiro_lista)

        if vitoria or velha:
            reiniciar_jogo()

        simbolo = trocar_a_vez(simbolo_anterior)

def reiniciar_jogo():

    jogar_novamente = input("Deseja iniciar um novo jogo? [S/N]\n")

    if jogar_novamente.lower() == 's':
        game()
    else:
        print("Fim de jogo")
        exit()