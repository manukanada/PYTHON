##Ejercicio 1
# try:
#     numero = int(input("Escribe un numero entero: "))
# except ValueError:
#     print("Error, tiene que introducir un numero entero")

##Ejercicio 2

# try:
#     numero1 = int(input("Escribe un numero entero: "))
#     numero2 = int(input("Escribe un numero entero: "))
#     division = numero1 / numero2
#     print("resultado", division)
# except ValueError:
#     print("Error, tiene que introducir un numero entero en ambas opciones")
# except ZeroDivisionError:
#     print("No puedes dividir un numero por 0")



##Ejercio3
#nombre_carpeta = input("Introduce el nombre de la carpeta que quieres crear: ")

##Ejercicio4
# servicios = ["ssh", "http", "https"]
# try:
#     posicion = int(input("Escribe una posicion del 1 al 3: "))
#     print(servicios[posicion-1])
# except ValueError:
#     print("Introduce numeros enteros")
# except IndexError:
#     print("Introduce numeros del 1 al 3")

##Ejercicio5
servidor = {
    "nombre": "web01",
    "ip": "192.168.1.20",
    "puerto": 80
}

clave = input("Introduce una clave (nombre, ip, puerto): ")

try:
    print(servidor[clave])
except KeyError:
    print("Has introducido una clave que no existe")