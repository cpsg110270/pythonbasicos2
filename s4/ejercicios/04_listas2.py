# sintaxis:   lista[inici:fin]
# el elemnto fin no es inclusivo

productos = ["Arroz", "Frijoles", "Leche", "Aceite","Azuca", "Café"]

print (productos
       )

#Toma los elemento del 1 al 3
print("productos del 1 al 3")
print(productos[1:4])

#Tomar los primero 3 elementos
print ("improme los 3 primeros")
print(productos[:3])

#obtener elementeos desde una posicion das hasa el final
print ("desde el 2")
print(productos[2:])


#obtener los ultimos 2 elementos indice en negativo
print ("los ultimos elemnmtos")
print(productos[-2:])

#obtener uno de cada dos elementos
print("Imprimir de 2 en 2")
print(productos[::2])

################ Agregar elementos
# Uso del método  append()
print("\nagregando elemento")

productos = ["Arroz", "Frijoles", "Leche"]
print(productos)

productos.append("Aceite")
print(productos)

##### agregar varios elementoe
### usar extend

productos.extend(["Azucar", "Cafe","Agua"])
print (productos)


## insertar en una posisicon especifica
#### usamos el insert
print("\n Insertando elementos")
print (productos)
productos.insert(1, "te")
print(productos)

#eliminat valores de la lista
#usamos remove
print("\n removiendo elementos")
print (productos)
productos.remove("te")
print(productos)

## Borrar por posicion
## usamos el Pop

print("\n removiendo elementos por posicion")
print(productos)
elimando = productos.pop(1)

print(f"Producto eliminado: {elimando}")
print(productos)

# elimina el ultimo elemento 
productos.pop()
print(productos)

# ordenando lista
#usamos sort
print("\nOrder listas")
precio = [350,232,129,80,500]
print (precio)
precio.sort()
print(precio)

precio.sort(reverse=True)
print(precio)

print("Uso de sorted")
precio = [350,232,129,80,500]

