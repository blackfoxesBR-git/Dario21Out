import os
import numpy as np
ppt=True 
i=1
while ppt:
    modo_jogo=0
    modo_jogo=int(input("Introduza 1 para um jogador e 2 para 2 jogadores: "))
    if i == 1:
        print("Rodada 1 começa!")
    match modo_jogo:
        case 1:
            j1 = int(input("Escolha 1- pedra, 2- papel, ou 3- tesoura ou outro numero para sair: "))
            match j1:
                case 1:
                    cpu = np.random.randint(1,3,1)
                    if cpu == 1:
                        print("Empate!!")
                    elif cpu == 2:
                        print("Perdeu!!")
                    elif cpu == 3:
                        print("Ganhou!!")
                case 2:
                    cpu = np.random.randint(1,3,1)
                    if cpu == 1:
                        print("Ganhou!!")
                    elif cpu == 2:
                        print("Empate!!")
                    elif cpu == 3:
                        print("Perdeu!!")
                case 3:
                    cpu = np.random.randint(1,3,1)
                    if cpu == 1:
                        print("Perdeu!!")
                    elif cpu == 2:
                        print("Ganhou!!")
                    elif cpu == 3:
                        print("Empate!!")
            retry=input("Quer jogar denovo? (s)sim (n)não: ")
            if retry == "s":
                i=i+1
                print("rodada ",i,"começa!")
            elif retry == "n":
                ppt=False
        case 2:
            j1=0
            j2=0

            j1 = int(input("Jogador 1, escolha 1- pedra, 2- papel, ou 3- tesoura: "))
            os.system('cls')
            j2 = int(input("Jogador 2, escolha 1- pedra, 2- papel, ou 3- tesoura: "))
            os.system('cls')

            match j1:
                case 1:
                    match j2:
                        case 1:
                            print("Empate, os 2 jogadores escolheram pedra")
                        case 2:
                            print("O jogador 2 venceu, pedra perde para papel")
                        case 3:
                            print("O jogador 1 venceu, pedra ganha a tesoura")
                case 2:
                    match j2:
                        case 1:
                            print("O jogador 1 venceu, papel ganha a pedra")
                        case 2:
                            print("Empate, os 2 jogadores escolheram papel")
                        case 3:
                            print("O jogador 2 venceu, tesoura ganha a papel")
                case 3:
                    match j2:
                        case 1:
                            print("O jogador 2 venceu, pedra ganha a tesoura")
                        case 2:
                            print("O jogador 1 venceu, tesoura ganha a papel")
                        case 3:
                            print("Empate, os 2 jogadores escolheram tesoura")
            retry=input("Quer jogar denovo? (s)sim (n)não: ")
            if retry == "s":
                    i=i+1
                    print("rodada ",i,"começa!")
            elif retry == "n":
                    ppt=False