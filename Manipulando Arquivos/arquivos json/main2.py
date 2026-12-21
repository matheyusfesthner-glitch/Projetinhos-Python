import json

dados_aluno= {"nome": "matheus","nota": 1.6,"aprovado": True}
enviar= json.dumps(dados_aluno, ensure_ascii= False)
print(enviar)
print()
print(dados_aluno)
resposta_api= '{"curso" : "Python", "modulos" : 10, "ativo": true}'
recebo= json.loads(resposta_api)
print(recebo["curso"])
print(type(recebo))