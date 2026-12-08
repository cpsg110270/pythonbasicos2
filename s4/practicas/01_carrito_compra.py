carrito = ["Arroz", "Frijoles", "Aceite","Azuca", "Café"]

print ("Carrito Inicial")
print (carrito)
# Agregar leche al final del carrito
print ("\n01. Agregando leche")
carrito.append("Leche")
print(carrito)

#Inserte Sal en la segunda  posicion
print ("\n02. Insertando sal en la posicion 2")
carrito.insert(2,"Sal")
print (carrito)

#Eli9minando el aceite
print ("\n0.3 Eliminado Aceite" )
carrito.remove("Aceite")
print(carrito)

#Retirar el ultimo elemeno con Pop
print("\n04. Eliminando el último elemento")
carrito.pop()
print(carrito)

#Oredenar alfabeticamente
print("\n05. Ordenando el carrito alfabeticamente")
carrito.sort()
print(carrito)

#06. muestr todos los productos
print("\n06. Muestre todos los productos")
print ("Lista del carrito:" )
print(carrito)
#for n in carrito:
#    print(carrito[n])

#muestr los tres primeros producto
print("\n07. Visualizar los tres promerops producto")
print(carrito[:3])

#muestr los dos ultimos
print ("\n 08. Muestre los 2 ultimos productos")
print(carrito[-2:])
