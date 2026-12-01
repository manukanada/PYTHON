##Ejercicio 01

nombre = "manuel"
edad = 21
altura = 1,75

print(type(nombre))
print(type(edad))
print(type(altura))

##Ejercicio 02

frase = "Python es divertido"
python = "python"

print("1. Frase en minusculas: ", frase.lower())
print("2. Longitud de frase: ", len(frase))
if python.lower() in frase.lower():
    print("python está dentro de la frase")
else:
    print("python no está dentro de la frase")
print("4. Mostrar frase al revés:", frase[::-1])

##Ejercicio 03

es_administrador = True

if es_administrador:
    print("Acceso de administrador")
else: 
    print("Acceso de usuario")

#Otra forma de hacerlo
# if es_administrador == True:
#     print("Acceso de administrador")
# else: 
#     print("Acceso de usuario")

##Ejercicio 04

# precio = int(input("precio: "))
# cantidad = int(input("Cantidad: "))

# importe = precio * cantidad
# print(importe)

##Ejercicio 05

nombre = input("Como te llamas:")
anio_nacimiento = int(input("Que año naciste:"))

edad = 2026-anio_nacimiento
print(nombre, ", tienes aproximadamente ", edad, "años." )