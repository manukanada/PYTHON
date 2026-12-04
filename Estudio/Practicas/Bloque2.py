import requests

# URL de la API
URL_PRODUCTOS = "https://dummyjson.com/products"

def obtener_productos(limite=10, skip=0):
    """Consulta DummyJSON y devuelve la lista 'products'.

    Propaga RequestException si falla HTTP o la conexión y ValueError si
    la respuesta no contiene la estructura esperada.
    """
    if not isinstance(limite, int) or isinstance(limite, bool) or limite <= 0:
        raise ValueError("El límite debe ser un entero positivo")

    respuesta = requests.get(
        URL_PRODUCTOS,
        params={"limit": limite, "skip": skip},
        timeout=10,
    )
    respuesta.raise_for_status()  #  Si error (400 a 599), excepción HTTPError; si ok devuelve None.
    datos = respuesta.json()

    if not isinstance(datos, dict) or not isinstance(datos.get("products"), list):
        raise ValueError("Respuesta inesperada: falta la lista 'products'")

    return datos["products"]

#Apartado 3.2
def mostrar_productos(productos):
    """Imprime un listado compacto sin alterar los datos."""
    if productos: #esto es para comprobar si la lista esta vacia o no
            print(f"{'ID':<4} {'PRODUCTO':<45} {'CATEGORÍA':<16} {'PRECIO':<10} {'STOCK':<6}")
            print("-"*79)
    
            for p in productos:
                print(f"{p['id']:<4} {p['title']:<45} {p['category']:<16} {p['price']:<10} {p['stock']:<6}")
    else:
        print("No hay más elementos en la lista ")


#Ejercicio 3.3
def buscar_por_titulo(productos, texto):
    texto = texto.strip().lower()
    res = []
    for p in productos:
        if texto in p['title'].lower():
            res.append(p)

    return res


def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False): #a Ango no le gustan este tipo de funciones con ifs continuos
#el hubiera hecho 3 funciones distintas muy sencillas por separado. De hecho es muy probable que la ponga en el examen.

    res = []
    for p in productos:
        if categoria != None:
            categoria = categoria.strip()
        if ( ( categoria == None or categoria == p['category'] ) 
             and ( precio_max == None or precio_max  > p['price'] )
             and ( solo_disponibles == False or p['stock'] > 0 )
           ):
           res.append(p)

    return res



#3.3 como le gusta a ango
def filtrar_por_categoria(productos, categoria):
    res = []

    categoria = categoria.strip()

    for p in productos:
        if p["category"] == categoria:
            res.append(p)

    return res

def filtrar_por_precio(productos, precio_max):
    res = []

    for p in productos:
        if p["price"] <= precio_max:
            res.append(p)

    return res

def filtrar_disponibles(productos):
    res = []

    for p in productos:
        if p["stock"] > 0:
            res.append(p)

    return res

#3.4
def calcular_estadisticas(productos):

    lproductos = productos
    total = len(lproductos)
    suma = 0
    stock = 0
    precio_medio = 0
    mas_caro = None
    por_categoria = {} #parto de un diccionario vacio y la categoria se va llenando en funcion de los productos


    if total != 0:
        mas_caro = lproductos[0] #será el producto con precio máximo
        for producto in lproductos:
            suma += producto["price"]
            stock += producto["stock"] #stock = stock + producto["stock"]
            if (mas_caro["price"] < producto["price"]):
                mas_caro = producto
            categoria = producto["category"]
            por_categoria[categoria] = por_categoria.get(categoria, 0) + 1

    precio_medio = suma / total

    res = {
       "total" : total,
       "precio_medio" : precio_medio,
       "unidades_en_stock" : stock,
       "por_categoria" : por_categoria,
       "mas_caro": mas_caro,
    }
    return res

#3.5
def analizar_reviews(producto):
    lreviews = producto.get("reviews", []) # .get, si no le indicas que te devuelva una lista vacia su valor por defecto es None. puede preguntarlo
    nreviews = len(lreviews)

    res = {
        "num_reviews": nreviews,
        "media_reviews": None,
        "positivas" : 0,
        }

    if nreviews != 0:
        suma = 0
        positivas = 0
        for review in lreviews:
            suma += review["rating"]
            if review["rating"] >=4:
                positivas += 1
        
        media = round (suma / nreviews, 2)

        res = { "num_reviews": nreviews,
                "media_reviews": media,
                "positivas" : positivas,

            }

    return res

def mostrar_ficha(producto):
    print("=== FICHA DEL PRODUCTO ===")
    print(f"Título: {producto['title']}")
    print(f"Identificador: {producto['id']}")
    print(f"Precio: {producto['price']} €")
    print(f"Existencias: {producto['stock']}")

    ltags = producto.get("tags", [])
    print("\nEtiquetas:")
    for tag in ltags:
        print(tag)

    medidas = producto.get("dimensions", {})
    print("\nDimensiones:")
    print(f"Ancho: {medidas.get('width', 'No disponible')}")
    print(f"Alto: {medidas.get('height', 'No disponible')}")
    print(f"Profundidad: {medidas.get('depth', 'No disponible')}")

    res = analizar_reviews(producto)
    print("\nReseñas:")
    print(f"Número de reseñas: {res['num_reviews']}")
    print(f"Media de reseñas: {res['media_reviews']}")
    print(f"Reseñas positivas: {res['positivas']}")

#3.6
def generar_alertas(productos, umbral=5):
    alertas = []
    for p in productos:
        stock = p["stock"]
        if stock == 0:
            alerta = {
                "id_producto": p["id"],
                "titulo": p["title"],
                "tipo": "AGOTADO",
                "mensaje": "Sin unidades del producto" 
            }
            alertas.append(alerta) 
        elif stock <= umbral:
            alerta = {
                "id_producto": p["id"],
                "titulo": p["title"],
                "tipo": "STOCK BAJO",
                "mensaje": "Quedan pocas unidades del producto" 
            }
            alertas.append(alerta)
        if p["rating"] < 3.0:
            alerta = {
                "id_producto": p["id"],
                "titulo": p["title"],
                "tipo": "Valoración_BAJA",
                "mensaje": f"Valoración {p["rating"]} baja" 
            }
            alertas.append(alerta)

    return alertas

#3.7
def buscar_por_id(productos, identificador):
    for p in productos:
        if p["id"] == identificador:
            return p

    return None

# 3.8
def mostrar_menu():
    print("=========== CENTRO DE CONTROL: DUMMYJSON ===========")
    print("1. Mostrar catálogo")
    print("2. Buscar por título")
    print("3. Filtrar por categoría, precio y disponibilidad")
    print("4. Mostrar estadísticas")
    print("5. Consultar ficha detallada")
    print("6. Mostrar alertas")
    print("0. Salir")


def menu(productos):
    mostrar_menu()
    opcion = input("Selecciona una opción: ")

    while opcion != "0":

        if opcion == "1":
            mostrar_productos(productos)

        elif opcion == "2":
            titulo = input("Introduce el título: ")
            res = buscar_por_titulo(productos, titulo)
            mostrar_productos(res)

        elif opcion == "3":
            categoria = input("Introduce la categoría: ")
            precio = float(input("Introduce el precio máximo: "))
            disponibles = input("¿Solo disponibles? (s/n): ")

            res = filtrar_por_categoria(productos, categoria)
            res = filtrar_por_precio(res, precio)

            if disponibles == "s":
                res = filtrar_disponibles(res)

            mostrar_productos(res)

        elif opcion == "4":
            res = calcular_estadisticas(productos)
            print(res)

        elif opcion == "5":
            identificador = int(input("Introduce el ID del producto: "))
            producto = buscar_por_id(productos, identificador)

            if producto != None:
                mostrar_ficha(producto)
            else:
                print("Producto no encontrado")

        elif opcion == "6":
            res = generar_alertas(productos)
            print(res)

        else:
            print("Opción desconocida")

        print()
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

    print("Saliendo del programa...")