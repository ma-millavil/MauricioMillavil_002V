def validar_no_vacio(texto):
    return len(texto.strip()) > 0

def validar_peso(peso):
    return peso > 0

def validar_si_no(opcion):
    return opcion.strip().lower() in ['s', 'n']

def validar_precio(precio):
    return precio > 0

def validar_unidades(unidades):
    return unidades >= 0

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: (1-6) "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción valida")
        except ValueError:
            print("Debe seleccionar una opción valida")

def buscar_codigo(diccionario, codigo):
    codigo_buscado = codigo.strip().upper()
    for clave in diccionario.keys():
        if clave.upper() == codigo_buscado:
            return True
    return False

def obtener_clave_exacta(diccionario, codigo):
    codigo_buscado = codigo.strip().upper()
    for clave in diccionario.keys():
        if clave.upper() == codigo_buscado:
            return clave
    return False

def unidades_categoria(productos, stock, categoria):
    cat_buscar = categoria.strip().lower()
    total_unidades = 0
    
    for codigo, datos in productos.items():
        if datos[1].strip().lower() == cat_buscar:
            total_unidades += stock[codigo][1]
    
    print(f"El total de unidades disponibles es : {total_unidades}")

def busqueda_precio(productos, stock, p_min, p_max):
    resultados = []

    for codigo, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            nombre_prod = productos[codigo][0]
            resultados.append(f"{nombre_prod}--{codigo}")
            
    resultados.sort()

    if len(resultados) == 0:
        print("No hay producto en ese rango de precios.")
    else:
        print(f"Los productos encontrados son: {resultados}")

def actualizar_precio(stock, codigo, nuevo_precio):
    if buscar_codigo(stock, codigo):
        clave_real = obtener_clave_exacta(stock, codigo)
        stock[clave_real][0] = nuevo_precio
        return True
    return False

def agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    codigo_up = codigo.strip().upper()
    if buscar_codigo(productos, codigo_up):
        return False
    
    productos[codigo_up] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    stock[codigo_up] = [precio, unidades]
    return True

def eliminar_producto(productos, stock, codigo):
    if buscar_codigo(productos, codigo):
        clave_real = obtener_clave_exacta(productos, codigo)
        productos.pop(clave_real)
        stock.pop(clave_real)
        return True
    return False

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

def principal():
    productos = {

    }

    stock = {   

    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        match opcion:
            case 1:
                cat_cons = input("Ingrese categoria a consultar: ")
                unidades_categoria(productos, stock, cat_cons)

            case 2:
                while True:
                    try:
                        p_min = int(input("Ingrese precio minimo: "))
                        p_max = int(input("Ingrese precio maximo: "))

                        if p_min < 0 or p_max < 0 or p_min > p_max:
                            print("Error: Los precios debes ser positivos y el minimo menor o igual al maximo.")
                            continue

                        busqueda_precio(productos, stock, p_min, p_max)
                        break
                    except ValueError:
                        print("Debe ingresar valores enteros")

            case 3:
                procesar_modificacion = True
                while procesar_modificacion:
                    cod = input("Ingrese codigo del producto: ")

                    try:
                        n_precio = int(input("Ingrese nuevo precio: "))
                        if not validar_precio(n_precio):
                            print("Error: El precio debe ser mayor que cero.")
                            continue

                    except ValueError:
                        print("Error: Debe ingresar un valor numerico.")
                        continue

                    if actualizar_precio(stock, cod, n_precio):
                        print("Precio actualizado")
                    else:
                        print("El codigo no existe")
                        
                    while True:
                        resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                        if resp in ['s', 'n']:
                            break
                        print("Error: Responda unicamente con 's' o 'n'.")
                        
                    if resp == 'n':
                        procesar_modificacion = False
                        
            case 4:
                print("=== INGRESO DE NUEVO PRODUCTO ===")
                
                cod = input("Ingrese codigo del producto: ")
                if not validar_no_vacio(cod):
                    print("Error: El codigo no puede estar vacio.")
                    continue
                if buscar_codigo(productos, cod):
                    print("Error: El codigo ya existe en el sistema.")
                    continue
                    
                nombre = input("Ingrese nombre: ")
                if not validar_no_vacio(nombre):
                    print("Error: El nombre no puede estar vacio.")
                    continue
                    
                categoria = input("Ingrese categoria: ")
                if not validar_no_vacio(categoria):
                    print("Error: La categoria no puede estar vacia.")
                    continue
                    
                marca = input("Ingrese marca: ")
                if not validar_no_vacio(marca):
                    print("Error: La marca no puede estar vacia.")
                    continue
                    
                try:
                    peso = float(input("Ingrese peso (kg): "))
                    if not validar_peso(peso):
                        print("Error: El peso debe ser un número mayor que cero.")
                        continue

                except ValueError:
                    print("Error: Debe ingresar un valor numerico para el peso.")
                    continue
                    
                imp_in = input("¿Es importado? (s/n): ")
                if not validar_si_no(imp_in):
                    print("Error: Debe responder con 's' o 'n'.")
                    continue
                es_importado = True if imp_in.strip().lower() == 's' else False
                
                cach_in = input("¿Es para cachorro? (s/n): ")
                if not validar_si_no(cach_in):
                    print("Error: Debe responder con 's' o 'n'.")
                    continue
                es_para_cachorro = True if cach_in.strip().lower() == 's' else False
                
                try:
                    precio = int(input("Ingrese precio: "))
                    if not validar_precio(precio):
                        print("Error: El precio debe ser un entero mayor que cero.")
                        continue
                        
                    unidades = int(input("Ingrese unidades: "))
                    if not validar_unidades(unidades):
                        print("Error: Las unidades deben ser mayores o iguales a cero.")
                        continue
                    
                except ValueError:
                    print("Error: El precio y las unidades deben ser valores enteros.")
                    continue
                

                if agregar_producto(productos, stock, cod, nombre, categoria, marca, peso, es_importado, es_para_cachorro, precio, unidades):
                    print("Producto agregado")
                else:
                    print("El codigo ya existe")
                    
            case 5:
                cod = input("Ingrese codigo del producto a eliminar: ")
                if eliminar_producto(productos, stock, cod):
                    print("Producto eliminado")
                else:
                    print("El codigo no existe")
                    
            case 6:
                print("Programa finalizado.")
                break

principal()

