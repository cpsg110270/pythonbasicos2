cliente ={
    "codigo": "C001",
    "nombre": "Carlos Ruiz",
    "telefono": "88887777",
    "ciudad": "Managua",
    "estado": "pendiente"
}

print("Nombre: ", cliente["nombre"])

#Consultar correo de forma segura
correo = cliente.get ("correo", "correo no registrado")


print("Correo: ", correo)


#Actualizar varios campor
cliente.update({
    "telefono": "12345678",
    "ciudad": "León",
    "estado": "Activo",
    "correo" : "carlos@empresa.com"
})

print(cliente)


#reto 

puntos_actuales = cliente.get("puntos", 0)
cliente["puntos"] = puntos_actuales + 50


print ("****************** ficha cliente **************")
for clave, valor in cliente.items():
    print(f"{clave}: {valor}")

                              