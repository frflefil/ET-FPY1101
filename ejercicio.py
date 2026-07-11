# =====================================================================
# 1. funciones de validacion y control de entrada
# =====================================================================

def leer_opcion() -> int:
    # variables para controlar la opcion y el ciclo de entrada
    opcion_seleccionada: int = 0
    buscando_opcion: bool = True
    texto_ingresado: str = ""
    
    while buscando_opcion:
        try:
            texto_ingresado = input("ingrese opcion: ")
            opcion_seleccionada = int(texto_ingresado)
            # validamos de forma directa si esta en el rango de opciones
            if 1 <= opcion_seleccionada <= 6:
                buscando_opcion = False
            else:
                print("debe seleccionar una opcion valida")
        except ValueError:
            print("debe seleccionar una opcion valida")
            
    return opcion_seleccionada


def buscar_codigo(diccionario_prendas: dict, codigo_prenda: str) -> bool:
    # variables para el estado de la busqueda
    codigo_existe: bool = False
    codigo_buscado_mayuscula: str = codigo_prenda.upper()
    clave_actual: str = ""
    
    # revisamos si el codigo ya existe ignorando mayusculas
    for clave_actual in diccionario_prendas:
        if clave_actual.upper() == codigo_buscado_mayuscula:
            codigo_existe = True
            
    return codigo_existe


# validaciones reducidas y directas utilizando retornos booleanos
def validar_codigo(diccionario_prendas: dict, codigo_prenda: str) -> bool:
    return bool(codigo_prenda and not codigo_prenda.isspace() and not buscar_codigo(diccionario_prendas, codigo_prenda))

def validar_texto(texto_campo: str) -> bool:
    return bool(texto_campo and not texto_campo.isspace())

def validar_unisex(texto_unisex: str) -> bool:
    return texto_unisex.lower() in ['s', 'n']

def validar_precio(texto_precio: str) -> bool:
    try:
        return int(texto_precio) > 0
    except ValueError:
        return False

def validar_unidades(texto_unidades: str) -> bool:
    try:
        return int(texto_unidades) >= 0
    except ValueError:
        return False


# =====================================================================
# 2. funciones operativas del sistema (logica del negocio)
# =====================================================================

def unidades_categoria(diccionario_prendas: dict, diccionario_bodega: dict, nombre_categoria: str):
    # variables para procesar y contar las unidades
    acumulador_unidades_totales: int = 0
    categoria_buscada_minuscula: str = nombre_categoria.lower()
    codigo_prenda_actual: str = ""
    lista_datos_prenda: list = []
    
    # sumamos de forma directa el stock si coincide la categoria
    for codigo_prenda_actual, lista_datos_prenda in diccionario_prendas.items():
        if lista_datos_prenda[1].lower() == categoria_buscada_minuscula and codigo_prenda_actual in diccionario_bodega:
            acumulador_unidades_totales += diccionario_bodega[codigo_prenda_actual][1]
                
    print(f"el total de unidades disponibles es: {acumulador_unidades_totales}")


def busqueda_precio(diccionario_prendas: dict, diccionario_bodega: dict, precio_minimo: int, precio_maximo: int):
    # lista para guardar las coincidencias y variables de lectura
    lista_prendas_encontradas: list = []
    codigo_prenda_actual: str = ""
    lista_datos_bodega: list = []
    
    # agrupamos los filtros en una sola condicion limpia
    for codigo_prenda_actual, lista_datos_bodega in diccionario_bodega.items():
        if precio_minimo <= lista_datos_bodega[0] <= precio_maximo and lista_datos_bodega[1] > 0 and codigo_prenda_actual in diccionario_prendas:
            lista_prendas_encontradas.append(f"{diccionario_prendas[codigo_prenda_actual][0]}--{codigo_prenda_actual}")
                
    if lista_prendas_encontradas:
        lista_prendas_encontradas.sort()
        print(f"las prendas encontradas son: {lista_prendas_encontradas}")
    else:
        print("no hay prendas en ese rango de precios.")


def actualizar_price(diccionario_prendas: dict, diccionario_bodega: dict, codigo_prenda: str, nuevo_precio_prenda: int) -> bool:
    # variables para localizar la prenda exacta
    codigo_buscado_mayuscula: str = codigo_prenda.upper()
    clave_actual: str = ""
    
    for clave_actual in diccionario_bodega:
        if clave_actual.upper() == codigo_buscado_mayuscula:
            diccionario_bodega[clave_actual][0] = nuevo_precio_prenda
            return True
    return False


def agregar_prenda(diccionario_prendas: dict, diccionario_bodega: dict, codigo_prenda: str, nombre_prenda: str, 
                   nombre_categoria: str, tamaño_talla: str, nombre_color: str, tipo_material: str, 
                   es_prenda_unisex: bool, precio_venta: int, unidades_stock: int) -> bool:
    if buscar_codigo(diccionario_prendas, codigo_prenda):
        return False
        
    diccionario_prendas[codigo_prenda] = [nombre_prenda, nombre_categoria, tamaño_talla, nombre_color, tipo_material, es_prenda_unisex]
    diccionario_bodega[codigo_prenda] = [precio_venta, unidades_stock]
    return True


def eliminar_prenda(diccionario_prendas: dict, diccionario_bodega: dict, codigo_prenda: str) -> bool:
    # variables para identificar la prenda a borrar
    codigo_buscado_mayuscula: str = codigo_prenda.upper()
    clave_actual: str = ""
    
    for clave_actual in list(diccionario_prendas.keys()):
        if clave_actual.upper() == codigo_buscado_mayuscula:
            del diccionario_prendas[clave_actual]
            del diccionario_bodega[clave_actual]
            return True
    return False


# =====================================================================
# 3. programa principal (flujo de ejecucion)
# =====================================================================

def main():
    # definicion de los diccionarios con la data base inicial de la tienda [cite: 22, 35]
    diccionario_prendas: dict = {
        'S001': ['polera basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['jeans slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['chaqueta urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['vestido sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['poleron cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['camisa formal', 'camisa', 'M', 'blanco', 'algodon', False]
    }
    
    diccionario_bodega: dict = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2]
    }
    
    # variable de control del menu principal
    opcion_menu_seleccionada: int = 0
    
    # variables auxiliares inicializadas al inicio de main
    solicitud_categoria: str = ""
    rango_precio_minimo: int = 0
    rango_precio_maximo: int = 0
    buscando_precios_rango: bool = True
    captura_precio_minimo: int = 0
    captura_precio_maximo: int = 0
    estado_continuar_actualizando: str = 's'
    codigo_prenda_actualizar: str = ""
    buscando_precio_actualizar: bool = True
    nuevo_precio_texto: str = ""
    input_codigo: str = ""
    input_nombre: str = ""
    input_categoria: str = ""
    input_talla: str = ""
    input_color: str = ""
    input_material: str = ""
    input_unisex_texto: str = ""
    input_precio_texto: str = ""
    input_unidades_texto: str = ""
    codigo_prenda_eliminar: str = ""
    
    # ciclo general del menu interactivo hasta marcar salir (6) [cite: 47]
    while opcion_menu_seleccionada != 6:
        print("\n========== menu principal ==========")
        print("1. unidades por categoria")
        print("2. busqueda de prendas por rango de precio")
        print("3. actualizar precio de prenda")
        print("4. agregar prenda")
        print("5. eliminar prenda")
        print("6. salir")
        print("=====================================")
        
        opcion_menu_seleccionada = leer_opcion()
        
        if opcion_menu_seleccionada == 1:
            solicitud_categoria = input("ingrese categoria a consultar: ")
            unidades_categoria(diccionario_prendas, diccionario_bodega, solicitud_categoria)
            
        elif opcion_menu_seleccionada == 2:
            buscando_precios_rango = True
            while buscando_precios_rango:
                try:
                    captura_precio_minimo = int(input("ingrese precio minimo: "))
                    captura_precio_maximo = int(input("ingrese precio maximo: "))
                    if 0 <= captura_precio_minimo <= captura_precio_maximo:
                        rango_precio_minimo = captura_precio_minimo
                        rango_precio_maximo = captura_precio_maximo
                        buscando_precios_rango = False
                    else:
                        print("los precios deben ser positivos y el minimo menor o igual al maximo.")
                except ValueError:
                    print("debe ingresar valores enteros")
                    
            busqueda_precio(diccionario_prendas, diccionario_bodega, rango_precio_minimo, rango_precio_maximo)
            
        elif opcion_menu_seleccionada == 3:
            estado_continuar_actualizando = 's'
            while estado_continuar_actualizando == 's':
                codigo_prenda_actualizar = input("ingrese codigo de la prenda: ")
                buscando_precio_actualizar = True
                
                while buscando_precio_actualizar:
                    nuevo_precio_texto = input("ingrese nuevo precio: ")
                    if validar_precio(nuevo_precio_texto):
                        buscando_precio_actualizar = False
                    else:
                        print("precio invalido. debe ser un entero mayor a cero.")
                
                if actualizar_price(diccionario_prendas, diccionario_bodega, codigo_prenda_actualizar, int(nuevo_precio_texto)):
                    print("precio actualizado")
                else:
                    print("el codigo no existe")
                    
                estado_continuar_actualizando = input("¿desea actualizar otro precio (s/n)?: ").lower()
                
        elif opcion_menu_seleccionada == 4:
            input_codigo = input("ingrese codigo de la prenda: ")
            input_nombre = input("ingrese nombre: ")
            input_categoria = input("ingrese categoria: ")
            input_talla = input("ingrese talla: ")
            input_color = input("ingrese color: ")
            input_material = input("ingrese material: ")
            input_unisex_texto = input("¿es unisex? (s/n): ")
            input_precio_texto = input("ingrese precio: ")
            input_unidades_texto = input("ingrese unidades: ")
            
            # validaciones en cadena limpias usando compuertas logicas elif secuenciales
            if not validar_codigo(diccionario_prendas, input_codigo):
                print("error: el codigo esta vacio o ya existe.")
            elif not validar_texto(input_nombre):
                print("error: el nombre no puede estar vacio.")
            elif not validar_texto(input_categoria):
                print("error: la categoria no puede estar vacia.")
            elif not validar_texto(input_talla):
                print("error: la talla no puede estar vacia.")
            elif not validar_texto(input_color):
                print("error: el color no puede estar vacio.")
            elif not validar_texto(input_material):
                print("error: el material no puede estar vacio.")
            elif not validar_unisex(input_unisex_texto):
                print("error: en 'es_unisex' debe ingresar 's' o 'n'.")
            elif not validar_precio(input_precio_texto):
                print("error: el precio debe ser un entero mayor que cero.")
            elif not validar_unidades(input_unidades_texto):
                print("error: las unidades deben ser un entero mayor o igual a cero.")
            else:
                if agregar_prenda(diccionario_prendas, diccionario_bodega, input_codigo, input_nombre, input_categoria, 
                                  input_talla, input_color, input_material, input_unisex_texto.lower() == 's', 
                                  int(input_precio_texto), int(input_unidades_texto)):
                    print("prenda agregada")
                else:
                    print("el codigo ya existe")
                    
        elif opcion_menu_seleccionada == 5:
            codigo_prenda_eliminar = input("ingrese codigo de la prenda que desea eliminar: ")
            if eliminar_prenda(diccionario_prendas, diccionario_bodega, codigo_prenda_eliminar):
                print("prenda eliminada")
            else:
                print("el codigo no existe")
                
    print("programa finalizado.")

if __name__ == "__main__":
    main()