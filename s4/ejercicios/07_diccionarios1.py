#dict ={key:value, .... }

cliente = {

    "nombre": "Ana",
    "edad" : 25,
    "telefono" : "12345678",
    "Ciudad" : "Managua"
}

print(cliente)

print(cliente["nombre"])
print(cliente["edad"])


# Agregar elementos al diccionario

cliente["correo"] = "ana@gmail.com"
print(cliente)


#Modificar valor a uyna llave existente
cliente["correo"] = "n/a"
print(cliente)

#consultar claveque pueda q no exista

#print(cliente["cedula"])  envia error de key invalido

print("Cédula:", cliente.get("cedula"))
print("Cédula:", cliente.get("cedula", "Cedula no registrada"))

if "cedula" in cliente:
    print("Cedula: ", cliente["cedula"])
else:
    print("cliente no tiene regitrado")
print ("*****************")
if "correo" in cliente:
    print("Correo: ", cliente["correo"])
else:
    print("cliente no tiene regitrado")

# para consultar las llaved d un diccionario usamos keys()

print(cliente.keys() )
    
# para consultar los valoere de las llaves un diccionario usamos values()

print(cliente.values())

#ecorrer diccionario con items

for clave, valor in cliente.items():
    print(f"{clave}: {valor}")

# Actualizar varios campos con update
cliente.update({
    "telefono" : "012365444",
    "cirreio" :"ana@gmail.com"
})
print(cliente)

cliente.update({
    "cedula" : "40111111111A",
    "estado" :"Activo"
})
print(cliente)

##Actualizacion segura con get()

cliente1 = {
    "nombre":"Juan",
    "edad":"30"
}

cedula = cliente1.get("cedula","n/a")
puntos = cliente1.get("puntos",0)
#liente1[puntos] = puntos + 10

print(cedula)
print(puntos)

#$elimina
ciudad_eloiminada = cliente1.pop("ciudad", None)

print(cliente1)
