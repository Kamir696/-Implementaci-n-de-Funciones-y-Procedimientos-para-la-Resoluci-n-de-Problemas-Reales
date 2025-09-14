

# Función para registrar entrada
# Agrega unidades al inventario de un producto, comprobando límites mínimo y máximo

def registrar_entrada(inventario, producto, cantidad, minimo_producto=10, maximo_producto=100):
    """
    Agrega unidades al inventario de un producto.
    - inventario: diccionario con el estado actual del inventario.
    - producto: nombre del producto.
    - cantidad: número de unidades a ingresar.
    - minimo_producto: cantidad mínima de inventario para reabastecimiento.
    - maximo_producto: capacidad máxima de almacenamiento.

    Retorna un diccionario con el estado actualizado o alerta si se excede el máximo.
    """
    # Verifica si el producto ya existe en el inventario
    if producto in inventario:
        # Calcula la nueva cantidad sumando la entrada
        nueva_cantidad = inventario[producto]["cantidad"] + cantidad
        # Verifica si se excede el máximo permitido
        if nueva_cantidad > inventario[producto]["maximo"]:
            # Ajusta la cantidad al máximo permitido
            inventario[producto]["cantidad"] = inventario[producto]["maximo"]
            # Retorna un mensaje de alerta indicando el exceso
            return {
                "producto": producto,
                "cantidad": inventario[producto]["cantidad"],
                "alerta": f"No se pudieron almacenar {nueva_cantidad - inventario[producto]['maximo']} unidades por exceder la capacidad máxima ({inventario[producto]['maximo']})."
            }
        else:
            # Si no se excede el máximo, actualiza la cantidad normalmente
            inventario[producto]["cantidad"] = nueva_cantidad
    else:
        # Producto nuevo: verificar si la cantidad inicial supera el máximo
        if cantidad > maximo_producto:
            # Ajusta la cantidad al máximo permitido y crea el registro del producto
            inventario[producto] = {"cantidad": maximo_producto, "minimo": minimo_producto, "maximo": maximo_producto}
            # Retorna alerta indicando el exceso
            return {
                "producto": producto,
                "cantidad": inventario[producto]["cantidad"],
                "alerta": f"No se pudieron almacenar {cantidad - maximo_producto} unidades por exceder la capacidad máxima ({maximo_producto})."
            }
        else:
            # Crea el registro del producto con la cantidad ingresada
            inventario[producto] = {"cantidad": cantidad, "minimo": minimo_producto, "maximo": maximo_producto}

    # Retorna estado actualizado si no hay alerta
    return {
        "producto": producto,
        "cantidad": inventario[producto]["cantidad"],
        "minimo": inventario[producto]["minimo"],
        "maximo": inventario[producto]["maximo"]
    }


# Función para registrar salida

def registrar_salida(inventario, producto, cantidad):
    """
    Resta unidades del inventario de un producto.
    Comprueba que haya suficiente stock.
    Retorna:
      - Diccionario con el estado actualizado del producto.
      - Mensaje de error si no hay suficiente stock o producto inexistente.
    """
    if producto in inventario:  # Verifica si el producto existe
        if inventario[producto]["cantidad"] >= cantidad:  # Comprobar stock suficiente
            inventario[producto]["cantidad"] -= cantidad  # Resta la cantidad solicitada
            return {
                "producto": producto,
                "cantidad": inventario[producto]["cantidad"]
            }
        else:  # No hay suficiente stock
            return {
                "producto": producto,
                "error": f"No hay suficiente stock. Solo hay {inventario[producto]['cantidad']} unidades disponibles."
            }
    else:  # Producto no existe
        return {
            "producto": producto,
            "error": "El producto no existe en el inventario."
        }

# Procedimiento para inventario óptimo

def calcular_inventario_optimo(inventario, producto):
    """
    Calcula el inventario óptimo de un producto como promedio entre mínimo y máximo.
    Muestra el resultado por pantalla, no retorna valor.
    """
    if producto in inventario:  # Verifica si el producto existe
        minimo = inventario[producto]["minimo"]  # Lee el mínimo
        maximo = inventario[producto]["maximo"]  # Lee el máximo
        optimo = (minimo + maximo) // 2  # Calcula el promedio
        print(f"Inventario óptimo de {producto}: {optimo} unidades")
    else:
        print(f"El producto {producto} no existe en el inventario.")


# Función de alertas de reabastecimiento

def alertas_reabastecimiento(inventario):
    """
    Revisa todos los productos y muestra cuáles necesitan reabastecimiento
    (cantidad menor o igual al mínimo).
    """
    alertas = []  # Lista vacía para guardar alertas
    for producto, datos in inventario.items():  # Recorre todos los productos
        if datos["cantidad"] <= datos["minimo"]:  # Compara stock con mínimo
            alertas.append({
                "producto": producto,
                "stock_actual": datos["cantidad"],
                "minimo_requerido": datos["minimo"]
            })
    
    # Mostrar alertas directamente
    if alertas:
        print(" Alertas de Reabastecimiento ")
        for alerta in alertas:
            print(alerta)
    else:
        print("No hay productos que necesiten reabastecimiento.")
    
    return alertas  # Retorna la lista de alertas por si se quiere usar en otra parte



# Función principal

def main():
    # Inventario inicial (diccionario vacío)
    inventario = {}

    
    # Registrar entradas
    print("Registro de Entradas")
    
    print(registrar_entrada(inventario, "Producto A", 50))  # Agrega 50 unidades
    print(registrar_entrada(inventario, "Producto B", 120))  # Excede máximo, ajusta y alerta
    print(registrar_entrada(inventario, "Producto C", 30, 5, 40))  # Producto con min/max personalizados
    print(registrar_entrada(inventario, "Producto X", 60))  # Nuevo producto que se acaba al sacar

    
    # Registrar salidas
    print("Registro de Salidas")
    
    print(registrar_salida(inventario, "Producto A", 30))  # Resta 30 unidades
    print(registrar_salida(inventario, "Producto B", 150))  # Excede stock, error
    print(registrar_salida(inventario, "Producto D", 10))  # Producto inexistente, error
    print(registrar_salida(inventario, "Producto X", 60))  # Resta todo el stock, queda en 0 

    
    # Inventario óptimo
    print("Cálculo de Inventario Óptimo")
    calcular_inventario_optimo(inventario, "Producto A")
    calcular_inventario_optimo(inventario, "Producto B")
    calcular_inventario_optimo(inventario, "Producto C")
    calcular_inventario_optimo(inventario, "Producto D")  # Producto inexistente
    calcular_inventario_optimo(inventario, "Producto X")  # Producto que se quedó sin stock

    
    # Alertas de reabastecimiento
    alertas_reabastecimiento(inventario)



# Punto de entrada

if __name__ == "__main__":
    main()
