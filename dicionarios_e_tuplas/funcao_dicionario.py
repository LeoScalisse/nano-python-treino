
def inserir(dicionario):
    chave = input("Digite o login: ").upper()
    nome = input("Digite o nome: ").upper()
    data = input("Digite a última data de acesso: ")
    estacao = input("Qual a última estação acessada: \n").upper()
    dicionario[chave] = [nome, data, estacao]
    print("Usuário cadastrado com sucesso.")

def pesquisar(dicionario, chave):
    lista = dicionario.get(chave)
    if lista is not None:
        print("Nome...........: " + lista[0])
        print("Último acesso..: " + lista[1])
        print("Última estação.: " + lista[2])
    else:
        print("Usuário não encontrado.")

def excluir(dicionario, chave):
    if dicionario.get(chave) is not None:
        del dicionario[chave]
        print("Usuário excluído com sucesso.")
    else:
        print("Usuário não encontrado.")

def listar(dicionario):
    if not dicionario:
        print("Nenhum usuário cadastrado.")
        return

    for chave, valor in dicionario.items():
        print("Objeto......")
        print("Login: ", chave)
        print("Dados: ", valor)

def perguntar():
    return input("O que deseja realizar? ").upper()
