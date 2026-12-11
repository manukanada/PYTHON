"""
===============================================================================
EXAMEN PRÁCTICO: SISTEMA DE GESTIÓN DE INVENTARIO Y CATÁLOGOS EN PYTHON
===============================================================================
Basado en las prácticas P01 y P02 de Zona Python.

ENUNCIADO DEL EXAMEN:
---------------------
El objetivo de este examen es desarrollar una aplicación de consola en Python
para consultar, filtrar y supervisar un catálogo de productos e inventario.
Se evaluará la capacidad para trabajar con listas de diccionarios, estructuras
anidadas, manejo de excepciones, cálculo de estadísticas y construcción de
menús interactivos.

Requisitos del Examen:
----------------------
1. Datos Base:
   - Se utilizará una lista de diccionarios (`PRODUCTOS_EJEMPLO`) que representa
     el catálogo de la empresa. Cada elemento contiene datos básicos (id, 
     title, category, price, stock, rating) y estructuras anidadas como listas
     (tags) y diccionarios (dimensions, reviews).

2. Apartado 1 - Visualización del Catálogo:
   - Implementar `mostrar_productos(productos)` para imprimir una tabla de
     texto formateada utilizando f-strings.
   - Si la lista está vacía, debe mostrar el mensaje: "No hay productos que mostrar."

3. Apartado 2 - Búsqueda y Filtrado:
   - Implementar `buscar_por_titulo(productos, texto)` para devolver una lista
     con las coincidencias (sin distinguir mayúsculas/minúsculas).
   - Implementar `filtrar_productos(productos, categoria, precio_max, solo_disponibles)`
     que combine filtros mediante lógica Y y devuelva siempre una lista nueva.

4. Apartado 3 - Cálculo de Estadísticas:
   - Implementar `calcular_estadisticas(productos)` que devuelva un diccionario
     con: total, precio_medio, mas_caro, unidades_en_stock y por_categoria.
   - Debe evitar errores de división por cero si la lista está vacía.

5. Apartado 4 - Estructuras Anidadas:
   - Implementar `analizar_reviews(producto)` que recorra la lista anidada
     `reviews` de un producto y devuelva: num_reviews, media_reviews y positivas (>= 4).
   - Implementar `mostrar_ficha(producto)` para mostrar los detalles completos.

6. Apartado 5 - Detección de Incidencias y Excepciones:
   - Implementar `generar_alertas(productos, umbral=5)` para detectar productos
     agotados (stock == 0), stock bajo (0 < stock <= umbral) o valoración baja (rating < 3.0).
   - Lanzar `ValueError` si se proporcionan argumentos inválidos.

7. Apartado 6 - Menú Principal e Integración:
   - Crear un menú interactivo en bucle que integre las funciones anteriores y
     se ejecute bajo el bloque `if __name__ == "__main__":`.
===============================================================================
"""

# =============================================================================
# REALIZACIÓN / SOLUCIÓN DEL EXAMEN
# =============================================================================

# -----------------------------------------------------------------------------
# 1. DATOS DE PRUEBA (Catálogo con estructuras anidadas)
# -----------------------------------------------------------------------------
PRODUCTOS_EJEMPLO = [
    {
        "id": 1,
        "title": "Teclado Mecánico RGB",
        "category": "perifericos",
        "price": 79.99,
        "stock": 12,
        "rating": 4.5,
        "tags": ["teclado", "gaming", "rgb"],
        "dimensions": {"width": 44.0, "height": 3.5, "depth": 13.5},
        "reviews": [
            {"rating": 5, "reviewerName": "Carlos", "comment": "Excelente tacto"},
            {"rating": 4, "reviewerName": "Ana", "comment": "Muy bueno pero ruidoso"}
        ]
    },
    {
        "id": 2,
        "title": "Monitor 27 Pulgadas 4K",
        "category": "monitores",
        "price": 299.50,
        "stock": 3,
        "rating": 4.8,
        "tags": ["pantalla", "4k"],
        "dimensions": {"width": 61.2, "height": 36.4, "depth": 7.2},
        "reviews": [
            {"rating": 5, "reviewerName": "David", "comment": "Colores impresionantes"}
        ]
    },
    {
        "id": 3,
        "title": "Ratón Óptico Inalámbrico",
        "category": "perifericos",
        "price": 19.99,
        "stock": 0,
        "rating": 2.8,
        "tags": ["raton", "inalambrico"],
        "dimensions": {"width": 10.0, "height": 4.0, "depth": 6.0},
        "reviews": [
            {"rating": 2, "reviewerName": "Elena", "comment": "Se desconecta a menudo"},
            {"rating": 3, "reviewerName": "Pedro", "comment": "Básico"}
        ]
    },
    {
        "id": 4,
        "title": "Servidor NAS 4-Bay",
        "category": "almacenamiento",
        "price": 450.00,
        "stock": 2,
        "rating": 4.2,
        "tags": ["redes", "nas", "backup"],
        "dimensions": {"width": 22.0, "height": 16.0, "depth": 23.0},
        "reviews": []
    }
]


# -----------------------------------------------------------------------------
# 2. MOSTRAR PRODUCTOS / INVENTARIO
# -----------------------------------------------------------------------------
def mostrar_productos(productos):
    """Muestra los productos recibidos en una tabla alineada mediante f-strings."""
    if not productos:
        print("\nNo hay productos que mostrar.")
        return

    print(f"\n{'ID':<5} {'PRODUCTO':<30} {'CATEGORÍA':<18} {'PRECIO':>10} {'STOCK':>8} {'RATING':>8}")
    print("-" * 83)
    for prod in productos:
        titulo = prod.get("title", "")[:28]
        categoria = prod.get("category", "")[:16]
        precio = prod.get("price", 0.0)
        stock = prod.get("stock", 0)
        rating = prod.get("rating", 0.0)
        
        print(f"{prod.get('id', 0):<5} {titulo:<30} {categoria:<18} {precio:>10.2f} {stock:>8} {rating:>8.1f}")
    print("-" * 83)


# -----------------------------------------------------------------------------
# 3. BÚSQUEDA Y FILTRADO
# -----------------------------------------------------------------------------
def buscar_por_titulo(productos, texto):
    """Devuelve una nueva lista con los productos cuyo título contiene el texto."""
    if not texto:
        return list(productos)
    
    texto_normalizado = texto.strip().lower()
    resultado = [
        prod for prod in productos 
        if texto_normalizado in prod.get("title", "").lower()
    ]
    return resultado


def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False):
    """Filtra la lista de productos por varios criterios combinables mediante Y."""
    resultado = []
    for prod in productos:
        if categoria and prod.get("category", "").lower() != categoria.strip().lower():
            continue
        if precio_max is not None and prod.get("price", 0.0) > precio_max:
            continue
        if solo_disponibles and prod.get("stock", 0) <= 0:
            continue
        resultado.append(prod)
    return resultado


# -----------------------------------------------------------------------------
# 4. ESTADÍSTICAS DEL CATÁLOGO
# -----------------------------------------------------------------------------
def calcular_estadisticas(productos):
    """Devuelve un diccionario con estadísticas globales del catálogo."""
    total = len(productos)
    if total == 0:
        return {
            "total": 0,
            "precio_medio": 0.0,
            "mas_caro": None,
            "unidades_en_stock": 0,
            "por_categoria": {}
        }

    suma_precios = sum(prod.get("price", 0.0) for prod in productos)
    precio_medio = round(suma_precios / total, 2)
    mas_caro = max(productos, key=lambda p: p.get("price", 0.0))
    unidades_en_stock = sum(prod.get("stock", 0) for prod in productos)
    
    por_categoria = {}
    for prod in productos:
        cat = prod.get("category", "sin_categoria")
        por_categoria[cat] = por_categoria.get(cat, 0) + 1

    return {
        "total": total,
        "precio_medio": precio_medio,
        "mas_caro": mas_caro,
        "unidades_en_stock": unidades_en_stock,
        "por_categoria": por_categoria
    }


# -----------------------------------------------------------------------------
# 5. ESTRUCTURAS ANIDADAS (RESEÑAS Y FICHAS)
# -----------------------------------------------------------------------------
def analizar_reviews(producto):
    """Calcula el número de reseñas, la media de puntuaciones y las positivas."""
    reviews = producto.get("reviews", [])
    num_reviews = len(reviews)
    
    if num_reviews == 0:
        return {
            "num_reviews": 0,
            "media_reviews": None,
            "positivas": 0
        }

    suma_ratings = sum(rev.get("rating", 0) for rev in reviews)
    media_reviews = round(suma_ratings / num_reviews, 2)
    positivas = sum(1 for rev in reviews if rev.get("rating", 0) >= 4)

    return {
        "num_reviews": num_reviews,
        "media_reviews": media_reviews,
        "positivas": positivas
    }


def mostrar_ficha(producto):
    """Muestra la información detallada de un producto específico."""
    if not producto:
        print("Producto no encontrado.")
        return

    resumen_rev = analizar_reviews(producto)
    dims = producto.get("dimensions", {})
    tags = ", ".join(producto.get("tags", []))

    print("\n==========================================")
    print(f"FICHA TÉCNICA: {producto.get('title')} (ID: {producto.get('id')})")
    print("==========================================")
    print(f"Categoría: {producto.get('category')}")
    print(f"Precio:    {producto.get('price'):.2f} €")
    print(f"Stock:     {producto.get('stock')} unidades")
    print(f"Etiquetas: {tags if tags else 'Ninguna'}")
    print(f"Dimensiones (W x H x D): {dims.get('width', 0)} x {dims.get('height', 0)} x {dims.get('depth', 0)} cm")
    print("Resumen de Reseñas:")
    print(f"  - Total reseñas: {resumen_rev['num_reviews']}")
    print(f"  - Valoración media: {resumen_rev['media_reviews'] if resumen_rev['media_reviews'] is not None else 'N/A'}")
    print(f"  - Reseñas positivas (>=4): {resumen_rev['positivas']}")
    print("==========================================\n")


# -----------------------------------------------------------------------------
# 6. DETECCIÓN DE INCIDENCIAS Y EXCEPCIONES
# -----------------------------------------------------------------------------
def generar_alertas(productos, umbral=5):
    """Genera alertas por stock bajo, agotado o valoraciones deficientes."""
    if not isinstance(umbral, int) or umbral < 0:
        raise ValueError("El umbral debe ser un entero no negativo.")

    alertas = []
    for prod in productos:
        stock = prod.get("stock", 0)
        rating = prod.get("rating", 0.0)
        titulo = prod.get("title", "")
        prod_id = prod.get("id")

        if stock == 0:
            alertas.append({
                "id_producto": prod_id,
                "titulo": titulo,
                "tipo": "AGOTADO",
                "mensaje": "El producto no tiene existencias disponibles."
            })
        elif 0 < stock <= umbral:
            alertas.append({
                "id_producto": prod_id,
                "titulo": titulo,
                "tipo": "STOCK_BAJO",
                "mensaje": f"Existencias por debajo del umbral ({stock} <= {umbral})."
            })

        if rating < 3.0:
            alertas.append({
                "id_producto": prod_id,
                "titulo": titulo,
                "tipo": "VALORACION_BAJA",
                "mensaje": f"Puntuación insatisfactoria ({rating} < 3.0)."
            })

    return alertas


# -----------------------------------------------------------------------------
# 7. MENÚ INTERACTIVO Y PROGRAMA PRINCIPAL
# -----------------------------------------------------------------------------
def menu_principal():
    """Ejecuta la consola interactiva de control de inventario."""
    inventario = list(PRODUCTOS_EJEMPLO)

    while True:
        print("\n=========== CENTRO DE CONTROL DE INVENTARIO ===========")
        print("1. Mostrar catálogo completo")
        print("2. Buscar producto por título")
        print("3. Filtrar por categoría, precio máximo o disponibilidad")
        print("4. Mostrar estadísticas del catálogo")
        print("5. Consultar ficha detallada de un producto")
        print("6. Mostrar alertas de inventario")
        print("0. Salir")
        print("=========================================================")
        
        opcion = input("Selecciona una opción: ").strip()

        try:
            if opcion == "1":
                mostrar_productos(inventario)
                
            elif opcion == "2":
                texto = input("Introduce el término de búsqueda: ")
                resultados = buscar_por_titulo(inventario, texto)
                mostrar_productos(resultados)
                
            elif opcion == "3":
                cat = input("Categoría (dejar en blanco para omitir): ")
                precio_input = input("Precio máximo (dejar en blanco para omitir): ")
                disp_input = input("¿Solo disponibles? (s/n): ").strip().lower()

                precio_max = float(precio_input) if precio_input else None
                solo_disp = disp_input == 's'
                categoria = cat if cat else None

                resultados = filtrar_productos(inventario, categoria, precio_max, solo_disp)
                mostrar_productos(resultados)

            elif opcion == "4":
                stats = calcular_estadisticas(inventario)
                print("\n--- ESTADÍSTICAS GLOBALES ---")
                print(f"Total productos: {stats['total']}")
                print(f"Precio medio: {stats['precio_medio']:.2f} €")
                print(f"Unidades totales en stock: {stats['unidades_en_stock']}")
                if stats['mas_caro']:
                    print(f"Producto más caro: {stats['mas_caro']['title']} ({stats['mas_caro']['price']:.2f} €)")
                print("Productos por categoría:")
                for c, cant in stats['por_categoria'].items():
                    print(f"  - {c}: {cant}")

            elif opcion == "5":
                prod_id_str = input("Introduce el ID del producto: ")
                prod_id = int(prod_id_str)
                producto = next((p for p in inventario if p.get("id") == prod_id), None)
                mostrar_ficha(producto)

            elif opcion == "6":
                umbral_str = input("Introduce el umbral de stock bajo (por defecto 5): ").strip()
                umbral = int(umbral_str) if umbral_str else 5
                alertas = generar_alertas(inventario, umbral)
                
                print(f"\n--- ALERTAS DETECTADAS ({len(alertas)}) ---")
                if not alertas:
                    print("No se detectó ninguna incidencia.")
                for a in alertas:
                    print(f"[{a['tipo']}] ID {a['id_producto']} - {a['titulo']}: {a['mensaje']}")

            elif opcion == "0":
                print("\nSaliendo del programa de gestión de inventario. ¡Hasta pronto!")
                break
            else:
                print("\nOpción no válida. Por favor, selecciona una opción entre 0 y 6.")

        except ValueError as e:
            print(f"\n[ERROR DE VALIDACIÓN]: {e}")
        except Exception as e:
            print(f"\n[ERROR INESPERADO]: {e}")


if __name__ == "__main__":
    menu_principal()
