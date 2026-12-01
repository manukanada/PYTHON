servidor = {
    "nombre": "web01",
    "ip": "192.168.1.20",
    "servicios": ["ssh", "http", "https"],
    "activo": True
}

##Ejercicio01
def muestra_servidor(servidor):
    for x in servidor:
        print(servidor[x])

muestra_servidor(servidor)

##Ejercicio02
def muestra_servidor(servidor):
    print("Nombre:", servidor["nombre"])
    print("IP:", servidor["ip"])

    if servidor["activo"]:
        print("Up")
    else:
        print("Down")


##Ejercicio03
puerto= int(input("Introduce el numero del puerto: "))
def puerto_valido(puerto):
    if puerto in range(1,65536):
        print(True)
    else:
        print(False)
puerto_valido(puerto)