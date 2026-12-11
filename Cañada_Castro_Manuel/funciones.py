#1
def mostrar_menu():
    print("=== CENTRO DE CONTROL DE COPIAS ===")
    print("1. Listar todas las tareas")
    print("2. Buscar una tarea por ID")
    print("3. Filtrar tareas por estado")
    print("4. Consultar almacenes")
    print("5. Mostrar alertas")
    print("0. Salir")

def menu(tareas, almacenes):
    mostrar_menu()
    opcion = input("Elige una opción: ")
    while opcion != "0":
        if opcion == "1":
            mostrar_tareas(tareas)

        elif opcion == "2":
                identificador = input("Identificador: ")
                res = buscar_tarea(tareas, identificador)

                if res != None:
                    mostrar_tareas([res])
                else:
                    print("No encontrado")
                    
        elif opcion == "3":
            estado = input("Introduce el rol (correcta, fallida, pendiente): ")
            res = filtrar_por_estado(tareas, estado)
            mostrar_tareas(res)

        elif opcion == "4":
            print("Opcion no disponible")

        elif opcion == "5":
            print("Opcion no disponible")

        else:
            print("Opción desconocida")

        mostrar_menu()
        opcion = input("Elige una opción: ")

print("Saliendo del programa...")
print("Los cambios no se conservan al reiniciar el script.")

#2
def mostrar_tareas(datos):
    """Muestra la información básica de los servidores recibidos."""
    if not datos:
        print("No existen tareas en los datos")
        return
    print(f"{'ID':<7} {'SERVIDOR':<13} {'DESTINO':<14} {'ESTADO':<18}{'TAMAÑO EN GB':<15}{'ACTIVIDAD':<12}" )
    print("-"*80)
    for x in datos:
        print(f"{x["id"]:<7} {x["servidor"]:<13}  {x["destino"]:<14}  {x["estado"]:<18}  {x["tamano_gb"]:<15}  {x["activa"]:<12}");

#3
def buscar_tarea(tareas, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""
    # identificador = input("Escribe el id de la tarea que quieres buscar: ")
    for x in tareas:
        if x['id'].lower() == identificador.lower():
            return x
    return None
    
#4
def filtrar_por_estado(tareas, estado):
    """Devuelve una lista con los servidores del estado indicado."""
    lista=[]
    for x in tareas:
        if x['estado'] == estado:
            lista.append(x)
    return lista

#5
    
#6