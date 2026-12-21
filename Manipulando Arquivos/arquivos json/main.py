import json
with open("Projetinhos-Python/livros.json",'r',encoding= "utf-8") as arquivo:
    livros= json.load(arquivo)

print("Livros Disponiveis para compra: ")
for i in livros:
    if i['em_estoque']:
        print(f"{i["titulo"]}- R${i["preco"]}")

print("\n")
print("Adicionando novo livro: ")
novo_livro= {
    "id": 3,
    "titulo": "Gato de Botas",
    "autor": "anonimo",
    "preco": 59.90,
    "em_estoque": True
}
livros.append(novo_livro)

with open("Projetinhos-Python/livros_atualizados.json","w",encoding="utf-8") as arquivo:
    json.dump(livros,arquivo,indent=4, ensure_ascii= False)