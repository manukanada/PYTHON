##Ejercicio 1. Mostrar inventario
def mostrar_inventario(servidores):
    """Muestra la información básica de los servidores recibidos."""
    if not servidores:
        print("No existen servidores en el inventario")
        return
    print(f"{'ID':<5} {'NOMBRE':<13} {'ROL':<16} {'ESTADO':<10}{'CPU':<8}{'RAM':<8}" )
    print("-"*95)
    for x in servidores:
        #print(f"{x["id"]} {x["nombre"]}  {x["rol"]}  {x["estado"]}  {x["cpu"]}  {x["ram"]}")
        print(f"{x["id"]:<5} {x["nombre"]:<13}  {x["rol"]:<16}  {x["estado"]:<10}  {x["cpu"]:<8}  {x["ram"]:<8}");


##Ejercicio 2. Búsqueda
def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""
    for x in servidores:
        if identificador == x['id']:
            return x 
    return None

    # id = int(input("Escribe el id del servidor que quieres buscar: "))
    # res = buscar_por_id(SERVIDORES, id)
    # if id in servidores:
    #     print(servidores[id])
    # else:
    #     print(None)

##Ejercicio 3
def filtrar_por_estado(servidores, estado):
    """Devuelve una lista con los servidores del estado indicado."""
    lista=[]
    for x in servidores:
        if x['estado'] == estado:
            lista.append(x)
    return lista

def filtrar_por_rol(servidores, rol):
    """Devuelve una lista con los servidores del rol indicado."""
    lista=[]
    for x in servidores:
        if x['rol'] == rol:
            lista.append(x)
    return lista

##Ejercicio 4
def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    
    total = len(servidores)
    lencendidos=filtrar_por_estado(servidores,'encendido')
    encendidos=len(lencendidos)
    apagados = total - encendidos

    if total != 0:
        disponibilidad = ( encendidos / total )* 100
    else:
        disponibilidad = 0.0

    ##Ejercicio 5
    suma = 0
    for servidor in lencendidos:
        suma = suma + servidor["cpu"] # suma += s["cpu"]
    cpu_media = suma / encendidos   

    suma= 0
    for servidor in lencendidos:
        suma = suma + servidor["ram"]
    ram_media = suma / encendidos
    
    resultado = {
        "total" : total,
        "encendidos": encendidos,
        "apagados" : apagados,
        "disponibilidad" : disponibilidad,
        "cpu_media" : cpu_media,
        "ram_media" : ram_media
    }
    return resultado

def mostrar_resumen(servidores):
    """Presenta las estadísticas de forma legible."""
    resultado = calcular_resumen(servidores)
    print(f"Total: {resultado['total']}")
    print(f"Encendidos: {resultado['encendidos']}")
    print(f"Apagados: {resultado['apagados']}")
    print(f"Disponibilidad: {resultado['disponibilidad']}%")
    print(f"CPU MEDIA: {resultado['cpu_media']:.2f}%")
    print(f"RAM MEDIA: {resultado['ram_media']:.2f}%")

##Ejercicio 6
def mostrar_servicios(servidor):
    """Muestra los servicios y su estado en un servidor."""
    servicios = servidor["servicios"]
    for clave in servicios:
        print(f"{clave}: {servicios[clave]}")

def mostrar_servicios_empresa(servidores):
    """Muestra los servicios y su estado de todos los servidores."""
    for x in servidores:
        mostrar_servicios(x)

def contar_servicios_inactivos(servidores):
    """Cuenta servicios inactivos en servidores encendidos.
       y lo devuelve comoo resultado"""
    contador = 0
    le = filtrar_por_estado(servidores, "encendido")
    for servidor in le:
        for clave, valor in servidor["servicios"].items():
            if valor == "inactivo":
                contador += 1
    return contador


#apartado 7
def cambiar_estado(servidores, identificador, nuevo_estado):
    """Simula un cambio entre 'encendido' y 'apagado'."""

    if nuevo_estado != "encendido" and nuevo_estado != "apagado":
        raise ValueError("Estado de servidor no válido.")

    servidor = buscar_por_id(servidores, identificador)

    if servidor == None:
        raise ValueError("No existe un servidor con ese ID.")

    servidor["estado"] = nuevo_estado

    return servidor

def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    """Simula un cambio entre 'activo' e 'inactivo'."""

    servidor = buscar_por_id(servidores, identificador)

    if servidor == None:
        raise ValueError("No existe un servidor con ese ID.")

    if servidor["estado"] != "encendido":
        raise ValueError("El servidor está apagado.")

    if nombre_servicio not in servidor["servicios"]:
        raise ValueError("El servicio no existe.")

    if nuevo_estado != "activo" and nuevo_estado != "inactivo":
        raise ValueError("Estado de servicio no válido.")

    servidor["servicios"][nombre_servicio] = nuevo_estado

    return servidor

#apartado 8
def mostrar_menu():
    print("=== CONSOLA DE INVENTARIO LINUX ===")
    print("1. Ver inventario")
    print("2. Buscar servidor por ID")
    print("3. Filtrar por rol")
    print("4. Resumen de la infraestructura")
    print("5. Ver servicios de un servidor")
    print("6. Cambiar estado de un servidor")
    print("7. Cambiar estado de un servicio")
    print("0. Salir")

def menu(lservidores):
    mostrar_menu()
    opcion = input("Elige una opción: ")
    while opcion != "0":
        if opcion == "1":
            mostrar_inventario(lservidores)

        elif opcion == "2":
            try:
                id = int(input("Identificador: "))
                res = buscar_por_id(lservidores, id)

                if res != None:
                    mostrar_inventario([res])
                else:
                    print("No encontrado")

            except ValueError:
                print("Identificador no válido")

        elif opcion == "3":
            rol = input("Introduce el rol: ")
            res = filtrar_por_rol(lservidores, rol)
            mostrar_inventario(res)

        elif opcion == "4":
            mostrar_resumen(lservidores)

        elif opcion == "5":
            try:
                id = int(input("Identificador: "))
                res = buscar_por_id(lservidores, id)

                if res != None:
                    mostrar_servicios(res)
                else:
                    print("No encontrado")

            except ValueError:
                print("Identificador no válido")

        elif opcion == "6":
            try:
                id = int(input("Identificador: "))
                estado = input("Nuevo estado: ")

                cambiar_estado(lservidores, id, estado)

            except ValueError as e:
                print(e)

        elif opcion == "7":
            try:
                id = int(input("Identificador: "))
                servicio = input("Nombre del servicio: ")
                estado = input("Nuevo estado: ")

                cambiar_servicio(lservidores, id, servicio, estado)

            except ValueError as e:
                print(e)

        else:
            print("Opción desconocida")

        mostrar_menu()
        opcion = input("Elige una opción: ")

print("Saliendo del programa...")
print("Los cambios no se conservan al reiniciar el script.")
    