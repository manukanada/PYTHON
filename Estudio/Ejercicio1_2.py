##Ejercicio01

#edad = int(input("Cuantos años tienes:"))

# if edad >= 18:
#     print("Eres mayor de edad")
# else:
#     print("Eres menos de edad")

##Ejercicio02

# numero = int(input("Escribe un numero:"))

# if numero > 0:
#     print(numero, "es positivo")
# elif numero < 0:
#     print(numero, "es negativo")
# else: 
#     print("tu numero es", numero)

##Ejercicio03

# edad = int(input("Escribe tu edad en años:"))
# saldo = int(input("Escribe tu saldo:"))

# if edad >= 18 and saldo > 0:
#     print("Acceso permitido")
# else:
#     print("Acceso denegado")

##Ejercicio04

# numero1 = int(input("Escribe un número: "))
# numero2 = int(input("Escribe un número: "))

# if numero1 > numero2:
#     print(numero1, "es mayor que", numero2)
# elif numero2 > numero1:
#     print(numero2, "es mayor que", numero1)
# else:
#     print(numero1, "y", numero2, "son iguales.")

##Ejercicio05

print("1. Crear usuario")
print("2. Eliminar usuario")
print("3. Salir")

opcion = int(input("Selecciona una opción: "))

match opcion:
    case 0:
        print("Esta opción no está disponible")
    case 1:
        print("Has elegido Crear el usuario")
    case 2:
        print("Has elegido Eliminar el usuario")
    case 3:
        print("Saliendo")
    case _:
        print("Esta opción no está disponible")

