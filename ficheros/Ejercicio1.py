# Creador de Logs: script que pida al usuario su nombre 
# y un mensaje. El script debe añadir (modo 'a') una 
# línea al fichero mi_log.txt con el formato: 
# [Nombre]: Mensaje. Si ejecutas el script 3 veces, 
# el fichero debería tener 3 líneas.

nombre = input("Nombre: ")
mensaje = input("Mensaje: ")

fichero = open("mi_log.txt", "a")

fichero.write(f"[{nombre}]: {mensaje}\n")

fichero.close()
print("Fichero modificado y cerrado.")

##CORRECCIÓN ANGO ES MAS NUEVO UTILIZAR EL WITH OPEN.
FICHERO = "mi_log.txt"
name = input("Nombre: ")
msg = input("Mensaje: ")

try:
    with open(FICHERO, "a") as f:
        contenido = f.write(f"[{name}]: {msg}\n")
except Exception as e:
    print("Error")
