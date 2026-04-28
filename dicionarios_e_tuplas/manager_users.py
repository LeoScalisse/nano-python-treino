from funcao_dicionario import excluir, inserir, listar, perguntar, pesquisar

usuarios = {}

print(
    "\nI - Inserir usuário\n"
    "P - Pesquisar usuário\n"
    "E - Excluir usuário\n"
    "L - Listar usuários\n"
)

while True:
    opcao = perguntar()
    if opcao == "I":
        inserir(usuarios)
    elif opcao == "P":
        pesquisar(usuarios, input("Digite o login do usuário a ser pesquisado: ").upper())
    elif opcao == "E":
        excluir(usuarios, input("Digite o login do usuário a ser excluído: ").upper())
    elif opcao == "L":
        listar(usuarios)
    else:
        print("Saindo...")
        break