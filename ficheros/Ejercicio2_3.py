# Lector de Configuración: Usando el fichero config.ini utilizado, escriba un script que lea el fichero línea por línea. Debe imprimir solo la línea que contiene la "ip".
# Contador de Líneas: Escribe un script que lea el fichero config.ini (o mi_log.txt si ya lo has creado). El script debe contar cuántas líneas tiene el fichero sin usar .read(). Al final, debe imprimir: El fichero tiene X líneas.
FICHERO = "config.ini"

contador= 0

try:
    with open(FICHERO, "r") as f:
        # 'f' se comporta como una lista de líneas
        for linea in f:
            linea_limpia = linea.strip()
            if "ip" in linea_limpia:
                print(f"{linea_limpia}")
                
            contador += 1
    print(f"El fichero tiene {contador} lineas")
except FileNotFoundError:
    print(f"¡Error! El fichero' '{FICHERO}' no existe.")
except Exception as e:
    print(f"Error {e}")
