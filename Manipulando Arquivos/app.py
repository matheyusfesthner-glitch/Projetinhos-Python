
#Mode
# r- leitura
# a- append
# w- escrita
# x- criar arquivo
# r+ - Leitura + Escrita
#with open("Projetinhos-Python/Manipulando Arquivos/test3.txt","x",encoding="utf-8") as arquivo:
    # r
    # print(arquivo.readable()) Verefica se o arquivo pode ser lido
    # lista =arquivo.readlines() Cria uma lista com as linhas do arquivo
    # print(arquivo.read()) Ler o arquivo e mostrar
    # print(arquivo.readline()) mostra a primeira linha
    # print(arquivo.readline()) segunda linha assim por diante

    # arquivo.write("python\n") escrever

import os
#excluir arquivos
if os.path.exists("Projetinhos-Python/Manipulando Arquivos/test2.txt"):
    os.remove("Projetinhos-Python/Manipulando Arquivos/test2.txt")
else:
    print("O aquivo nao existe")
#exluir pastas
if os.path.exists("lindao"):
    print("existe")
    os.rmdir("lindao")