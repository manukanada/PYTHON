import funciones2 as f
from productos import LISTA_dummy, PRODUCTOS_EJEMPLO 

lista = LISTA_dummy #f.obtener_productos()
# print(lista)

# f.mostrar_productos(lista)
# f.mostrar_productos([])

# texto = input("texto a buscar en el title: ")
# encontrados = f.buscar_por_titulo(lista, texto)
# f.mostrar_productos(encontrados)

# res = f.filtrar_productos(lista, "furniture", None, True)
# f.mostrar_productos(res)

#3.4
# res = f.calcular_estadisticas(lista)
# print(res)

#3.5
# res = f.analizar_reviews(lista[0])
# print(res)

#3.6
res = f.generar_alertas(lista)
print(res)