##Ejercicio01

servidor = {
    "nombre": "Amazon", 
    "ip": "192.168.0.1", 
    "puerto": 443
}

# print(servidor)

##Ejercicio02

usuario = {
    "nombre": "Ana",
    "edad": 21,
    "activo": True
}
# print(usuario["nombre"])
# print(usuario["edad"])
# print(usuario["activo"])

##Ejercicio03

usuario["edad"] = 22
usuario["email"] = "ana@gmail.com"
# print(usuario)

##Ejercicio04

equipo = {
    "hostname": "server01",
    "ip": "192.168.1.10",
    "so": "Linux"
}

# clave = input("Escribe el nombre de una clave (hostname, ip, so):")

# if clave in equipo:
#     print(equipo[clave])
# else:
#     print("Esa clave no existe")

##Ejercicio05

puertos = {
    "ssh": 22,
    "http": 80,
    "https": 443
}

# for x in puertos:
#     print(x, " => ", puertos[x] )

##Ejercicio06

persona = {
    "nombre": "Luis",
    "ciudad": "Cádiz"
}

# print(persona.get("nombre"))
# print(persona.get("telefono", "No disponible"))


