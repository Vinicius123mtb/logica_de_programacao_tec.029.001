import os


# declaração de dicionário
usuario = {
    'nome':"Vinicius Eduardo",
    'idade': 25,
    'email': "viniciusedu19@gmial.com",
    'cpf': "123.456.789-01"
}

os.system('cls')

# exibe dado por dado
print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')}")
print(f"E-mail: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")