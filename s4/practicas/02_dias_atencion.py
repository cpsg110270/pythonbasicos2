print("01. Crear tupla con dias de atencio")
dias_atencion =("Lunes", "Martes", "Miercoles","Jueves","Viernes")

print("\n02. Horario de atencio")
horas_atencion = ("08:00", "17:00")

print("\n mostrar 1 y ultimo dia de antencio")
 
print("Dia inicial: ", dias_atencion[0])
print("Dia final :", dias_atencion[-1])

print("\n04 mostrat hora ")
di , df = horas_atencion
print ("Hora inicial: ", di)
print ("Hora final : ", df)


print ("\05 comprobar si sabado esta ")
print ("Sabado" in dias_atencion)


print("\n 06 dias de atencio")
for dia in dias_atencion:
    print(dia)

print ("\n 07 total dias atencio")
print(dias_atencion(len))
