##Ejercicio01

# puertos = [22, 53, 80, 443, 8080]

# print(puertos)
# print(puertos[0])
# print(puertos[-1])
# print(len(puertos))

##Ejercicio02

# usuarios = ["ana", "luis", "marta"]

# print(usuarios)

# usuarios[0] = "alfredo"
# usuarios.append("raquel")
# usuarios.insert(1, "carlos")
# print(usuarios)

##Ejercicio03

# ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]

# usuario_IP = input("Escribe la IP que quieres buscar:")

# if usuario_IP in ips:
#     print("La IP está en la lista")
# else: 
#     print("La IP no está en la lista")

##Ejercicio04

# ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]

# usuario_IP = input("Escribe la IP que quieres buscar:")

# if usuario_IP in ips:
#     print("La IP está en la lista")
# else: 
#     print("La IP no está en la lista")

# try:
#     posicion = ips.index(usuario_IP)
#     print(f"{usuario_IP} está en la posicion {posicion}")
# except ValueError:
#     print("Debe introducir la ip correctamente")

##Ejercicio05

# edades = [34, 18, 55, 21, 40]

# edades.sort()
# print(edades)
# edades.reverse()
# print(edades)

##Ejercicio06

# nombres = input("Escribe varios nombres separados por comas: ")

# lista_nombres = nombres.split(",")

# for nombre in lista_nombres:
#     print(nombre)

##Ejercicio07

# notas = input("Escribe varios numeros separados por ;")

# lista_notas = notas.split(";")

# suma = 0
# for x in lista_notas:
#     suma = suma + float(x)
# media = suma / len(lista_notas)

# print(media)

##Ejercicio08

numeros = ["10", "20", "30", "40"]
print(numeros)
numeros = [int(x) for x in numeros]
print(numeros)

