productos2 =[]

productos1 = ["Arroz", "Frijoles", "Leche", "Aceite","Azuca"]

print(productos1)
print(productos2)

print(productos1[-1])    # el indice de las listas se usa en los corchetes. El indice inicia en 0

# se accede a los elementos en forma ascendete (indices positivo) y de descendente (indice negativo)


print(productos1[0])
print(productos1[1])
print(productos1[2])
print(productos1[3])
print(productos1[4])

print ("------ indices negativo")
print(productos1[-1])
print(productos1[-2])
print(productos1[-3])
print(productos1[-4])

# para conocer el tamaño de la lista utilizamos len
print ("\nlongitud de la lista")
print (len(productos1))

print (productos1[-5]) # si la magnitud del indice negativo coindiden con la longitud de la lista, muetra el elmento del indice 0

cnt =len(productos1)
for i in range (0,50):
    if i >= 0 and i< cnt:
        print(productos1[i])
    else:
        print(f"indice {i} no existe en la lista")




