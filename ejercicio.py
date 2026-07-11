# =====================================================================
# 1. funciones de validacion y control de entrada
# =====================================================================

def leer_opcion() -> int:
    # inicializacion de variables al principio de la funcion para control de flujo
    opcion_seleccionada: int = 0
    texto_ingresado: str = ""
    
    # el ciclo evalua una condicion numerica directa
    while opcion_seleccionada < 1 or opcion_seleccionada > 6:
        try:
            texto_ingresado = input("ingrese opcion: ")
            opcion_seleccionada = int(texto_ingresado)
            if opcion_seleccionada < 1 or opcion_seleccionada > 6:
                print("debe seleccionar una opcion valida")
        except ValueError:
            # captura de error de tipo para asegurar que el dato sea un entero valido antes de avanzar
            print("debe seleccionar una opcion valida")
            opcion_seleccionada = 0
            
    return opcion_seleccionada


def buscar_codigo(diccionario_prendas: dict, codigo_prenda: str) -> int:
    # las estructuras se reciben por parametro evitando estrictamente el uso de variables globales
    codigo_encontrado: int = 0
    codigo_buscado_mayuscula: str = codigo_prenda.upper()
    clave_actual: str = ""
    
    # busqueda insensible a mayusculas mediante el recorrido secuencial del diccionario
    for clave_actual in diccionario_prendas:
        if clave_actual.upper() == codigo_buscado_mayuscula:
            codigo_encontrado = 1
            
    # retorno de estado entero (1 o 0)
    return codigo_encontrado


# validaciones independientes del sistema que retornan estados numericos 1 (valido) o 0 (invalido)
def validar_codigo(diccionario_prendas: dict, codigo_prenda: str) -> int:
    if not codigo_prenda or codigo_prenda.isspace():
        return 0
    if buscar_codigo(diccionario_prendas, codigo_prenda) == 1:
        return 0
    return 1

def validar_texto(texto_campo: str) -> int:
    if not texto_campo or texto_campo.isspace():
        return 0
    return 1

def validar_unisex(texto_unisex: str) -> int:
    if texto_unisex.lower() in ['s', 'n']:
        return 1
    return 0

def validar_precio(texto_precio: str) -> int:
    try:
        if int(texto_precio) > 0:
            return 1
        return 0
    except ValueError:
        return 0

def validar_unidades(texto_unidades: str) -> int:
    try:
        if int(texto_unidades) >= 0:
            return 1
        return 0
    except ValueError:
        return 0


# =====================================================================
# 2. funciones operativas del sistema (logica del negocio)
# =====================================================================

def unidades_categoria(diccionario_prendas: dict, diccionario_bodega: dict, nombre_categoria: str):
    # declaracion previa de acumuladores y variables al inicio del bloque operativo
    acumulador_unidades_totales: int = 0
    categoria_buscada_minuscula: str = nombre_categoria.lower()
    codigo_prenda_actual: str = ""
    lista_datos_prenda: list = []
    
    # procesamiento de colecciones mediante cruce indexado por llave
    for codigo_prenda_actual, lista_datos_prenda in diccionario_prendas.items():
        if lista_datos_prenda[1].lower() == categoria_buscada_minuscula and codigo_prenda_actual in diccionario_bodega:
            acumulador_unidades_totales += diccionario_bodega[codigo_prenda_actual][1]
                
    print(f"el total de unidades disponibles es: {acumulador_unidades_totales}")


def busqueda_precio(diccionario_prendas: dict, diccionario_bodega: dict, precio_minimo: int, precio_maximo: int):
    # aislamiento de estructuras temporales al inicio de la funcion
    lista_prendas_encontradas: list = []
    codigo_prenda_actual: str = ""
    lista_datos_bodega: list = []
    
    for codigo_prenda_actual, lista_datos_bodega in diccionario_bodega.items():
        if precio_minimo <= lista_datos_bodega[0] <= precio_maximo and lista_datos_bodega[1] > 0 and codigo_prenda_actual in diccionario_prendas:
            lista_prendas_encontradas.append(f"{diccionario_prendas[codigo_prenda_actual][0]}--{codigo_prenda_actual}")
                
    # control de flujo basado en la longitud de la coleccion
    if len(lista_prendas_encontradas) > 0:
        lista_prendas_encontradas.sort()
        print(f"las prendas encontradas son: {lista_prendas_encontradas}")
    else:
        print("no hay prendas en ese rango de precios.")


def actualizar_price(diccionario_prendas: dict, diccionario_bodega: dict, codigo_prenda: str, nuevo_precio_prenda: int) -> int:
    codigo_buscado_mayuscula: str = codigo_prenda.upper()
    clave_actual: str = ""
    
    # busqueda e integracion directa sobre los valores de la estructura enviada por referencia
    for clave_actual in diccionario_bodega:
        if clave_actual.upper() == codigo_buscado_mayuscula:
            diccionario_bodega[clave_actual][0] = nuevo_precio_prenda
            return 1
    return 0


def agregar_prenda(diccionario_prendas: dict, diccionario_bodega: dict, codigo_prenda: str, nombre_prenda: str, 
                   nombre_categoria: str, tamaño_talla: str, nombre_color: str, tipo_material: str, 
                   es_prenda_unisex: str, precio_venta: int, unidades_stock: int) -> int:
    
    if buscar_codigo(diccionario_prendas, codigo_prenda) == 1:
        return 0
        
    diccionario_prendas[codigo_prenda] = [nombre_prenda, nombre_categoria, tamaño_talla, nombre_color, tipo_material, es_prenda_unisex]
    diccionario_bodega[codigo_prenda] = [precio_venta, unidades_stock]
    return 1


def eliminar_prenda(diccionario_prendas: dict, diccionario_bodega: dict, codigo_prenda: str) -> int:
    codigo_buscado_mayuscula: str = codigo_prenda.upper()
    clave_actual: str = ""
    
    for clave_actual in list(diccionario_prendas.keys()):
        if clave_actual.upper() == codigo_buscado_mayuscula:
            del diccionario_prendas[clave_actual]
            del diccionario_bodega[clave_actual]
            return 1
    return 0


# =====================================================================
# 3. programa principal (flujo de ejecucion)
# =====================================================================

def main():
    # inicializacion de los diccionarios base del negocio en el contexto local de main
    # los valores descriptivos unisex se parametrizan como cadenas de texto ('s'/'n')
    diccionario_prendas: dict = {
        'S001': ['polera basica', 'polera', 'M', 'negro', 'algodon', 's'],
        'S002': ['jeans slim', 'pantalon', 'L', 'azul', 'denim', 'n'],
        'S003': ['chaqueta urban', 'chaqueta', 'M', 'gris', 'poliester', 's'],
        'S004': ['vestido sol', 'vestido', 'S', 'rojo', 'lino', 'n'],
        'S005': ['poleron cozy', 'poleron', 'XL', 'verde', 'algodon', 's'],
        'S006': ['camisa formal', 'camisa', 'M', 'blanco', 'algodon', 'n']
    }
    
    diccionario_bodega: dict = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2]
    }
    
    # declaracion explicita y tipado de la totalidad de las variables al comienzo del bloque principal
    opcion_menu_seleccionada: int = 0
    solicitud_categoria: str = ""
    
    rango_precio_minimo: int = -1
    rango_precio_maximo: int = -1
    captura_precio_minimo: int = 0
    captura_precio_maximo: int = 0
    
    estado_continuar_actualizando: str = 's'
    codigo_prenda_actualizar: str = ""
    precio_es_valido: int = 0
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
    
    # control del ciclo del menu por evaluacion de desigualdad numerica directa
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
            rango_precio_minimo = -1
            rango_precio_maximo = -1
            
            while rango_precio_minimo == -1:
                try:
                    captura_precio_minimo = int(input("ingrese precio minimo: "))
                    captura_precio_maximo = int(input("ingrese precio maximo: "))
                    if 0 <= captura_precio_minimo <= captura_precio_maximo:
                        rango_precio_minimo = captura_precio_minimo
                        rango_precio_maximo = captura_precio_maximo
                    else:
                        print("los precios deben ser positivos y el minimo menor o igual al maximo.")
                except ValueError:
                    print("debe ingresar valores enteros")
                    
            busqueda_precio(diccionario_prendas, diccionario_bodega, rango_precio_minimo, rango_precio_maximo)
            
        elif opcion_menu_seleccionada == 3:
            estado_continuar_actualizando = 's'
            while estado_continuar_actualizando == 's':
                codigo_prenda_actualizar = input("ingrese codigo de la prenda: ")
                precio_es_valido = 0
                
                while precio_es_valido == 0:
                    nuevo_precio_texto = input("ingrese nuevo precio: ")
                    precio_es_valido = validar_precio(nuevo_precio_texto)
                    if precio_es_valido == 0:
                        print("precio invalido. debe ser un entero mayor a cero.")
                
                if actualizar_price(diccionario_prendas, diccionario_bodega, codigo_prenda_actualizar, int(nuevo_precio_texto)) == 1:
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
            
            # estructura de control secuencial que evalua el cumplimiento de cada restriccion de forma independiente
            if validar_codigo(diccionario_prendas, input_codigo) == 0:
                print("error: el codigo esta vacio o ya existe.")
            elif validar_texto(input_nombre) == 0:
                print("error: el nombre no puede estar vacio.")
            elif validar_texto(input_categoria) == 0:
                print("error: la categoria no puede estar vacia.")
            elif validar_texto(input_talla) == 0:
                print("error: la talla no puede estar vacia.")
            elif validar_texto(input_color) == 0:
                print("error: el color no puede estar vacio.")
            elif validar_texto(input_material) == 0:
                print("error: el material no puede estar vacio.")
            elif validar_unisex(input_unisex_texto) == 0:
                print("error: en 'es_unisex' debe ingresar 's' o 'n'.")
            elif validar_precio(input_precio_texto) == 0:
                print("error: el precio debe ser un entero mayor que cero.")
            elif validar_unidades(input_unidades_texto) == 0:
                print("error: las unidades deben ser un entero mayor o igual a cero.")
            else:
                if agregar_prenda(diccionario_prendas, diccionario_bodega, input_codigo, input_nombre, input_categoria, 
                                  input_talla, input_color, input_material, input_unisex_texto.lower(), 
                                  int(input_precio_texto), int(input_unidades_texto)) == 1:
                    print("prenda agregada")
                else:
                    print("el codigo ya existe")
                    
        elif opcion_menu_seleccionada == 5:
            codigo_prenda_eliminar = input("ingrese codigo de la prenda que desea eliminar: ")
            if eliminar_prenda(diccionario_prendas, diccionario_bodega, codigo_prenda_eliminar) == 1:
                print("prenda eliminada")
            else:
                print("el codigo no existe")
                
    print("programa finalizado.")

if __name__ == "__main__":
    main()