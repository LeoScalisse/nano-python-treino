with open("teste.txt", "r") as arquivo:
    conteudo = arquivo.read()
print(f"Tipo de dado da variável: {type(conteudo)}")
print(f'Conteúdo do arquivo: {conteudo}')