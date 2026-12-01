import os

##Ejercicio01
directorio_actual = os.getcwd()
print(directorio_actual)

##Ejercicio02
tmp=os.listdir("/tmp")
for x in tmp:
    print(x)

##Ejercicio03
nombre = input("Escribe tu nombre de usuario: ")
os.mkdir("/tmp/"+nombre)
print("directorio creado")
print(tmp)

##Ejercicio04
os.rename("/tmp/informe.txt", "/tmp/informe.old")