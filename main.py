import json

ARQUIVO CADASTROS "cadastros.json"

def exibir menu():

print("\n MENU CADASTRO")
print("1. Cadastrar pessoa")
print("2. Ver cadastros")
print("3. Sair").
print("")

def carregar cadastros ():
try:
    with open(ARQUIVO CADASTROS, "w", encoding="utf-8") as arquivo:
json.dump(cadastros, arquivo, indent 4, ensure_ascii=false)

def carregar_cadastros():

try:

with open(ARQUIVO CADASTROS, "r", encoding="utf-8") as arquivo:
except (FileNotFoundError, Json.JSONDecodeError):
return json.load(arquivo)
return []

def cadastrar pessoa(cadastros):

nome Input("Name: ")
Idade Input("Idade: ")
turma Input("Turma: ")
curso Input("Curso:)
            
cadastros.append({"Name": nome, "Idade"; idade, "Turma": turma, "Curso": curso))
salvar_cadastros (cadastros)
print("Cadastro realizado com sucesso!")

def ver cadastros (cadastros):
    if not cadastros:
        print("\nNenhum cadastro realizado.")
else:
    print("\nLISTA DE CADASTROS")
    for 1, pessoa in enumerate(cadastros, 1):
        print(f"(1). Nome: pessoa 'Nose']), Idade: (pessoa Idade"]), Turma: pessoa [Turma"]), Curso: pessoal Curso 1")
input("\nPressione Enter para voltar ao menu...")

def main():
cadastros = carregar cadastros ()
while True:
    exibir_menu()
    opcao input("Escolha uma opção: ")
    if opcao == "1":
        cadastrar_pessoa (cadastros)
    elif opcao == "2":
            print("obrigado por utilizar o sistema de cadastro")
            break
    else:
        print("Opção invalidat Tente novamente.")

if _name_== "_main_":
main()
