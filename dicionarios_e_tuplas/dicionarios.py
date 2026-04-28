usuarios={}
usuarios={
    "Chaves":["Chaves Silva","17/06/1975","Recep_01"],
    "Quico":["Enrico Flores","03/06/1976","Raiox_02"], # Será substituído pela linha 5
    "Quico":["Enrico Flores","03/06/1976","Raiox_03"]
    }
usuarios["Florinda"]=["Florinda Flores", "26/11/2017", "Recep_01"] # Será sobsrescrito pela liha 8
usuarios["Florinda"]=["Florinda Flores", "26/11/2016", "Recep_01"]

print(f"Usuarios: {usuarios}")
print("##############========#########")
print(f"Dados: {usuarios.get('Chaves')}")