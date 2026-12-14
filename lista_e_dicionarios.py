# Exercício 8: Desafio extra - Lista de pessoas (10min)

pessoa1 = {
    "nome": "Ana",
    "idade": 28,
    "cargo": "Desenvolvedora"
}

pessoa2 = {
    "nome": "Carlos",
    "idade": 31,
    "cargo": "Analista"
}

pessoa3 = {
    "nome": "Bia",
    "idade": 25,
    "cargo": "Estagiária"
}

pessoas = [
    pessoa1,
    pessoa2,
    pessoa3
]

# 1. Qual é o nome da primeira pessoa?
print(pessoas[0]["nome"])

# 2. Qual é o cargo de Carlos?
print(pessoas[1]["cargo"])

# 3. Qual é a idade de Bia?
print(pessoas[2]["idade"])

# Exercício 9: Desafio extra 2 - final (10min)
produto1 = {
 "nome": "Teclado",
 "preco": 120.50,
 "categoria": "Periféricos",
 "estoque": 10
}

produto2 = {
 "nome": "Mouse",
 "preco": 58.99,
 "categoria": "Periféricos",
 "estoque": 5
}

produto3 = {
 "nome": "Monitor",
 "preco": 999.99,
 "categoria": "Periféricos",
 "estoque": 2
}

produtos = [
    produto1,
    produto2,
    produto3
]

# 1. mostre o nome do primeiro produto;
print(produtos[0]["nome"])

# 2. mostre o preço do segundo produto;
print(produtos[1]["preco"])

# 3. altere o estoque do ultimo produto para `9`;
produtos[2]["estoque"] = 9

# 4. imprima a lista de dicionários atualizada no terminal.
print(produtos)