import json
from pathlib import Path


ARQUIVO_JSON = Path(__file__).with_name("inventario_json.json")
inventario = {}


def ler_opcao():
    while True:
        entrada = input(
            "Digite:\n"
            "<1> para registrar ativo\n"
            "<2> para exibir ativos armazenados\n"
            "<3> para sair\n"
        )

        if entrada in {"1", "2", "3"}:
            return int(entrada)

        print("Opção inválida. Digite 1, 2 ou 3.")


opcao = ler_opcao()

while 0 < opcao < 3:
    if opcao == 1:
        resp = "S"
        while resp == "S":
            numero_patrimonial = input("Digite o número patrimonial: ")
            inventario[numero_patrimonial] = [
                input("Digite a data da última atualização: "),
                input("Digite a descrição: "),
                input("Digite o departamento: "),
            ]
            resp = input("Digite <S> para continuar. ").upper()

        with ARQUIVO_JSON.open("w", encoding="utf-8") as arq_json:
            json.dump(inventario, arq_json, ensure_ascii=False, indent=2)
        print("JSON gerado!")

    elif opcao == 2:
        if not ARQUIVO_JSON.exists():
            print("Nenhum arquivo JSON foi gerado ainda.")
        else:
            with ARQUIVO_JSON.open("r", encoding="utf-8") as arq_json:
                resultado = json.load(arq_json)

            for chave, dado in resultado.items():
                print("Número patrimonial:", chave)
                print("Data.........:", dado[0])
                print("Descrição....:", dado[1])
                print("Departamento.:", dado[2])

    opcao = ler_opcao()
