import Bloque2 as f
from productos import LISTA_dummy, PRODUCTOS_EJEMPLO 

lista = LISTA_dummy #f.obtener_productos()
# print(lista)

# #3.2
# f.mostrar_productos(lista)
# f.mostrar_productos([])

# #3.3
# texto = input("texto a buscar en el title: ")
# encontrados = f.buscar_por_titulo(lista, texto)
# f.mostrar_productos(encontrados)

# res = f.filtrar_productos(lista, "beauty", None, True)
# f.mostrar_productos(res)

#3.3 como le gusta a ango
# # Filtrar por categoría
# res = filtrar_por_categoria(PRODUCTOS, "informatica")
# print(res)

# # Filtrar por precio máximo
# res = filtrar_por_precio(PRODUCTOS, 100)
# print(res)

# # Filtrar disponibles
# res = filtrar_disponibles(PRODUCTOS)
# print(res)

#3.4
# res = f.calcular_estadisticas(lista)
# print(res)

#3.5
# res = f.analizar_reviews(lista[0])
# print(res)

# f.mostrar_ficha(lista[0])
#3.6
# res = f.generar_alertas(lista)
# print(res)

#3.7
f.menu(lista)