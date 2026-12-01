##Ejercicio01
# for i in range(0,10):
#     print(f"{i} ", end=" ")

##Ejercicio02
# for i in range(1,11):
#     print(f"{i} ", end=" ")

##Ejercicio03

# numero = int(input("Escribe un numero entero positivo:"))

# suma = 1
# for i in range(suma, numero + 1):
#     print(i)
#     suma = suma + i

# print("suma:", suma)

##Ejercicio04

# numero = int(input("Introduce un número (0 para terminar): "))

# while numero != 0:
#     print("Has introducido un numero distinto de 0")
#     numero = int(input("Introduce un número (0 para terminar): "))
# print("Fin del programa, has introducido 0")


##Ejercicio05

# while True:
#     numero = int(input("Introduce un número (0 para terminar): "))
#     if numero == 0:
#         break
#     print("Has introducido un numero distinto de 0")
# print("Fin del programa, has introducido 0")

##Ejercicio06

# palabra = input("Escribe una palabra: ")

# for letra in palabra:
#     print(letra)

##Ejercicio07

palabra = input("Escribe una palabra: ")

for i in range(len(palabra)):
    print(f"{i}: {palabra[i]}")