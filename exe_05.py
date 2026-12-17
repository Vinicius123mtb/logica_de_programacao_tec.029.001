import os

usuario = {}

os.system("cls")

while True:
    usuario['nome'] = input("Informe o nome: ").strip().title()
    usuario['idade'] = int(input("Informe a idade: "))
    usuario['email'] = input("Informe o e-mail: ").strip().lower()
    usuario['cpf'] = input("Informe o CPF: ").strip()
    usuario['telefone'] = input("Informe o telefone: ").strip()
    os.system("cls")
    usuarios = [
        {
            'nome': "",
            'idade': "",
            'email': "",
            'cpf': "",
            'telefone': ""
        }
    ]
    os.system("cls")

    for usuario in usuarios:
        for chave, valor in usuario.items():
            print(f"{chave.capitalize()}: {valor}")
        print(f"\n{'-'*40}\n")
      


