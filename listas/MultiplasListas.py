equipamentos = []
valores = []
seriais = []
departamentos = []
resposta = "S"
while resposta == "S":
    equipamentos.append(input("Equipamento: "))
    valores.append(float(input("Valor: ")))
    seriais.append(int(input("Número Serial: ")))
    departamentos.append(input("Departamento: "))
    resposta = input("Digite 'sim' para continuar: ").upper()

for k in range(0,len(equipamentos)):
    print("Equipamento..: ", (k+1))
    print("Nome.........: ", equipamentos[k])
    print("Valor........: ", valores[k])
    print("Serial.......: ", seriais[k])
    print("Departamento.: ", departamentos[k]) 
    
    