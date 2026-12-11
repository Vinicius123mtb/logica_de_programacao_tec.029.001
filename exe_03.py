# TODO: exe_03.py
# Crie um programa para um cinema, onde o usuário informa o nome
# e a idade, e em seguida, limpa o terminal e exibe uma lista de
# 5 filmes, suas respectivas salas e a classificação indicativa.
# O usuário deverá escolher a sala do filme desejado, e o programa
# deverá imprimir o ingresso e encerrar, caso o usuário tenha a
# idade mínima para ver o filme. Senão, o programa deve bloquear
# a entrada do usuário e re-exibir o menu para que o mesmo possa
# escolher outro filme.

import os

os.system("cls")

nome = input("Informe seu nome: ").strip().title()
idade = int(input("Informe sua idade: "))

os.system("cls")

while True:

    print("1 - Sala01, Filme01")
    print("2 - Sala02, Filme02")
    print("3 - Sala03, Filme 03")
    print("4 - Sala04, Filme 04")
    print("5 - Sala05, Filme 05")
    sala = input("Qual a sala desejada? ").strip()
    os.system("cls")

    match sala:
        case "1":
            print("Classificação indicativa: 14")

            if idade >=14:
                print("Ingresso liberado.")
                break
            else:
                print("Idade não permitida.")
            continue
        case "2":
            print("Classificação indicativa: 16")

            if idade >=16:
                print("Ingresso liberado.")
                break
            else:
                print("Idade não permitida.")
            continue
        case "3":
            print("Classificação indicativa: 10")

            if idade >=10:
                print("Ingresso liberado.")
                break
            else:
                print("Idade não permitida.")
            continue
        case "4":
            print("Classificação indicativa: 18")

            if idade >=18:
                print("Ingresso liberado.")
                break
            else:
                print("Idade não permitida.")
            continue
        case "5":
            print("Classificação Indicativa Livre(L)")
            print("Ingresso liberado.")
            break
        case _:
            print("Sala inválida")
            continue













    
    







