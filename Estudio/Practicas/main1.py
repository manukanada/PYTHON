from servidores import SERVIDORES, LISTAUNO;
import Bloque1 as f

#Ejercicio 1
mostrar_inventario=f.mostrar_inventario(SERVIDORES)
print(mostrar_inventario)

#Ejercicio 2
buscar_id=f.buscar_por_id(SERVIDORES,101)
# print(buscar_id)
f.mostrar_inventario([buscar_id])

#Ejercicio 3
filtrar_estado=f.filtrar_por_estado(SERVIDORES, 'encendido')
f.mostrar_inventario(filtrar_estado)

filtrar_rol=f.filtrar_por_rol(SERVIDORES, 'web')
f.mostrar_inventario(filtrar_rol)

#Ejercicio 4
resumen=f.calcular_resumen(SERVIDORES)
print(resumen)

f.mostrar_resumen(SERVIDORES)

# Ejercicio 6
# Mostrar los servicios de todos los servidores
f.mostrar_servicios_empresa(SERVIDORES)

# Contar los servicios inactivos
inactivos = f.contar_servicios_inactivos(SERVIDORES)
print(f"Servicios inactivos en servidores encendidos: {inactivos}")

f.menu(SERVIDORES)