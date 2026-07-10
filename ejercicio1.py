
"""
PROGRAMA DE ADMINISTRACIÓN FITPASS
"""

# --------- Bloque de creacion de diccionarios ---------

def crear_datos_planes(nombre: str, tipo: str, duracion_meses: int, acceso_piscina: bool, incluye_clases: bool, horario: str) -> list:
    datos_planes = [nombre.strip().capitalize(), tipo.strip().lower(), duracion_meses, acceso_piscina, incluye_clases, horario]
    return datos_planes

def crear_datos_inscripciones(precio: int, cupos:int) -> list:
    datos_inscripciones = [precio, cupos]
    return datos_inscripciones

# --------- Bloque de funciones de validacion ---------

def validar_opcion(opcion):
    if 1 <= opcion <= 6:
        return True
    else:
        print("Debe seleccionar una opcion valida. Ingresar un numero del 1 al 6")
        return False

def validar_nombre(nombre: str) -> bool:
    nombre = nombre.strip()

    if nombre != "" and nombre.replace(" ", "").isalpha():
        return True
    else:
        return False

def validar_tipo(tipo: str) -> bool:
    tipo = tipo.lower()

    if tipo in ["mensual", "trimestral", "anual"]:
        return True
    else:
        return False

def validar_duracion_meses(duracion_meses: int) -> bool:

    if duracion_meses > 0:
        return True
    else:
        return False

def validar_acceso_piscina(acceso_piscina: str) -> bool:
    if acceso_piscina in ["s", "si", "n", "no"]:
        return True
    else:
        return False

def validar_clases(incluye_clases: str) -> bool:
    if acceso_piscina in ["s", "si", "n", "no"]:
        return True
    else:
        return False

def validar_horario(horario: str) -> bool:
    horario = horario.strip()

    if nombre != "":
        return True
    else:
        return False

def validar_precio(precio: int) -> bool:
    if precio > 0:
        return True
    else:
        return False

def validar_cupos(cupos: int) -> bool:
    if cupos > 0:
        return True
    else:
        return False

def validar_codigo(codigo: str) -> bool:
    if codigo != "":
        if len(codigo) == 4:
            if codigo[0].upper() == "F":
                if codigo[1:].isdigit():
                    return True
    else:
        return False
    

# --------- Bloque de funciones menu ---------

def menu():
    print("============== MENU PRINCIPAL ==============")
    print("1.- Cupos por tipo de plan")
    print("2.- Busqueda de planes por rango de precio")
    print("3.- Actualizar precio del plan")
    print("4.- Agregar plan")
    print("5.- Eliminar plan")
    print("6.- Salir")
    print("============================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
            if validar_opcion(opcion):
                return opcion
        except ValueError:
            print("Debe ingresar un numero entero")

def buscar_plan(inscripciones: dict, codigo: str) -> bool:
    codigo = codigo.upper().strip()
    if codigo in inscripciones:
        return True
    else:
        return False

def cupos_tipo(planes: dict, inscripciones: dict, tipo: str):
    tipo = tipo.lower().strip()
    tipo_total = 0

    for i in planes:
        datos_planes = planes[i]
        tipo_planes = datos_planes[1].lower()

        if tipo_planes == tipo:
            tipo_disponible = inscripciones[i][1]
            tipo_total = tipo_total + tipo_disponible
            
    return tipo_total


def busqueda_precio(planes: dict, inscripciones: dict, p_min: int, p_max:int):
    lista_encontrados = []

    #'F001': [14990, 30]
    for i in inscripciones:
        precio = inscripciones[i][0]
        cupos_disponible = inscripciones[i][1]

        if (p_max >= precio) and (precio >= p_min) and cupos_disponible > 0:
            nombre_plan = planes[i][0]
            resultado = (i, nombre_plan, precio, cupos_disponible)
            lista_encontrados.append(resultado)

    lista_encontrados.sort()

    if len(lista_encontrados) == 0:
        print("No se encontro cupos en ese rango de precio")
    else:
        print("Cupos encontrados: ")
        for resultado in lista_encontrados:
            print(f"Codigo: {resultado[0]} -- Plan: {resultado[1]} -- Precio: {resultado[2]}")
            
          
def actualizar_precio(planes: dict, inscripciones: dict, codigo: str, nuevo_precio: int) -> bool: 
    codigo = codigo.upper().strip()

    if buscar_plan(planes, codigo):
        inscripciones[codigo][0] = nuevo_precio
        return True
    else:
        return False

def agregar_plan(planes: dict, inscripciones: dict, codigo: str, datos_planes: list, datos_inscripciones: list) -> bool:
    codigo = codigo.upper().strip()

    if buscar_plan(planes, codigo):
        return false

    planes[codigo] = datos_planes
    inscripciones[codigo] = datos_inscripciones
    return True

def elminar_producto(planes: dict, inscripciones: dict, codigo: str) -> bool:
    codigo = codigo.upper.strip()

    if buscar_plan(planes, codigo):
        del planes[codigo]
        del inscripciones[codigo]
        return True
    else:
        return False    

# --------- Bloque funcion principal ---------

def main():
    # Lista de datos dadas como ejemplo para comprobar su funcionamiento
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'libre'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
        }
    inscripciones = {
        'F001': [14990, 30], 
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15]
        }
    
    while True:
        menu()
        opcion = leer_opcion()

        # Cupos por tipo de entrada
        if opcion == 1:

            tipo = input("Ingresa el tipo de plan a buscar: ")

            if validar_tipo(tipo):   
                tipo_total = cupos_tipo(planes, inscripciones, tipo)

                print(f"El total de todos los planes procesados del tipo '{tipo}' es: {tipo_total}")

            else:
                print("Debe ingresar una de estas categorias: 'mensual', 'trimestral', 'anual'")

        # Busqueda de planes por rango de precio
        elif opcion == 2:
            #Precio_min
            while True:
                try:
                    precio_min = int(input("Ingrese un valor min: "))
                    if validar_precio(precio_min):
                        precio_min = precio_min
                        break
                except ValueError:
                    print("Debe ingresar un numero entero")

            #Precio_max:
            while True:
                try:
                    precio_max = int(input("Ingrese un valor: "))
                    if validar_precio(precio_max):
                        precio_max = precio_max
                        break
                except ValueError:
                    print("Debe ingresar un numero entero")

            if precio_min > precio_max:
                print("El precio minimo no puede ser mayor al precio maximo")
            else:
                busqueda_precio(planes, inscripciones, precio_min, precio_max)

        elif opcion == 3:
            codigo = input("Ingrese un codigo para actualizar plan: ")
            if validar_codigo(codigo):
                nuevo_precio = int(input("Ingresar el nuevo valor: "))

                if validar_precio(nuevo_precio):

                    if actualizar_precio(planes, inscripciones, codigo, nuevo_precio):
                        print("Precio actualizado")


        elif opcion == 4:
            codigo = input("Ingresar codigo nuevo: ")

            if validar_codigo(codigo):
                if not buscar_plan(inscripciones, codigo):
                    
                    while True:
                        nombre = input("Ingresar nombre: ")
                        if validar_nombre(nombre):
                            return nombre
                        else:
                            print("Ingresa un nombre valido")

                    while True:    
                        tipo = input("Ingresa un tipo de plan")
                        if validar_tipo(tipo):
                            return tipo
                        else:
                            print("Debe ingresar si es mensual, trimestral o anual")

                    while True:
                        try: 
                            duracion_meses = int(input("Ingresa la duracion del plan: "))
                            if validar_duracion_meses(duracion_meses):
                                return duracion_meses
                            else:
                                print("Debe ingresar un dato mayor a 0")
                        except ValueError:
                            print("Debe ingresar un numero entero")

                    while True:
                        acceso_piscina = input("Ingrese si tiene acceso a la piscina (s/n): ")
                        if validar_acceso_piscina(acceso_piscina):
                            return acceso_piscina
                        else:
                            print("Solo puede ingresar 's', 'si', 'n' o 'n'")

                    while True:
                        inluye_clases = input("Ingrese si tiene clases (s/n): ")
                        if validar_clases(incluye_clases):
                            return incluye_clases
                        else:
                            print("Solo puede ingresar 's', 'si', 'n' o 'n'")

                    while True:
                            horario = input("Ingrese un horario: ")
                            if validar_horario(horario):
                                return horario
                            else:
                                print("Ingrese un horario valido")
                                
                    while True:
                        try: 
                            precio = int(input("Ingrese un precio"))
                            if validar_precio(precio):
                                return precio
                            else:
                                print("Debe ingresar un dato mayor a 0")
                        except ValueError:
                            print("Debe ingresar un numero entero")

                    while True:
                        try: 
                            cupos = int(input("Ingrese la cantidad de cupos: "))
                            if validar_precio(cupos):
                                return cupos
                            else:
                                print("Debe ingresar un dato mayor a 0")
                        except ValueError:
                            print("Debe ingresar un numero entero")

                    datos_planes= crear_datos_planes(nombre, tipo, duracion_meses, acceso_piscina, incluye_clases, horario)
                    datos_incripciones = crear_datos_inscripciones(precio, cupos)

                    if agregar_plan(planes, inscripciones, codigo, datos_planes, datos_incripciones):
                        print("Datos agregados")

        elif opcion == 5:
            codigo = input("Ingresa el codigo del producto a eliminar: ")
            if buscar_plan(inscripciones, codigo):
                resultado = eliminar_plan(planes, inscripciones, codigo)
                if resultado:
                    print("Eliminado")
                else:
                    print ("No existe")
            
            elif opcion == 6:
                print("Programa finalizado")
                break
        
# --------- Bloque de ejecucion ---------
if __name__ == "__main__":
    main()
            
