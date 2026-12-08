productos = [
    {
        "codigo": "P001",
        "nombre": "Cuaderno",
        "categoria": "Papeleria",
        "precio": 45.0,
        "existencias": 12
    },
    {
        "codigo": "P002",
        "nombre": "Lapiz",
        "categoria": "Papeleria",
        "precio": 8.0,
        "existencias": 0
    },
    {
        "codigo": "P003",
        "nombre": "Carpeta",
        "categoria": "Papeleria",
        "precio": 32.5,
        "existencias": 5
    }
]




def calcular_subtotal(precio, existencia):
    return precio * existencia



for p in productos:
    precio=p["precio"]
    existencia = p["existencias"]
   # print(f"Nombre: {p["nombre"]} : C$ {preci * existencia}")
    print(f"Nombre: {p["nombre"]} : C$ {calcular_subtotal(precio, existencia)}")

print ("******** total general")
def total_general(lista_productos):
    total = 0
    for p in lista_productos:
        total += calcular_subtotal(p["precio"], p["existencias"])

    return total


gran_total = total_general(productos)
print(f"Total General = {gran_total:.2f}")


def mostrar_bienvenida():
    print("=====================================")
    print("Bienvenido a nuestra tienda")
    print("=====================================")


mostrar_bienvenida()

