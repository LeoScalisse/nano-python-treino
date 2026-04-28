def exibir_menu():
    print("Digite a opção desejada: \n"
        "1> Resgistrar ativo\n"
        "2> Para persistir em ativo\n"
        "3> Para exibir ativo armazenados\n"
        "4> Sair do programa\n")
    

inventario = {}

print(exibir_menu())

opcao = int(input("Digite a opção desejada: \n") )

while opcao > 0 and opcao < 4:
    if opcao == 1:
        resp = "S"
        while resp == "S":
            inventario[input("Número patrimonial: ")] = [
                input("Descrição: "),
                input("Data da última atualização: "),
                input("Departamento: ")]
            resp = input("Deseja registrar outro ativo? (S/N): ").upper()
    elif opcao == 2:
        with open("inventario.csv", "a") as inv:
            for chave, valor in inventario.items():
                inv.write(f"{chave}; {valor[0]}, {valor[1]}, {valor[2]}")
                print("Ativo persistido com sucesso.")
    elif opcao == 3:
        with open("inventario.csv", "r") as inv:
            print(inv.readlines())
    print(exibir_menu())
    opcao = int(input("Digite a opção desejada: \n") )