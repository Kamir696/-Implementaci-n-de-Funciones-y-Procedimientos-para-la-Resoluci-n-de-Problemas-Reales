
# Funciones

#Seccion para las maquinas

# recibe una lista de máquinas y muestra su estado actual
def monitorear_maquinas(maquinas):
    """
    Función para monitorear el estado de las máquinas.
    Recorre cada máquina y muestra su estado actual.
    Retorna la lista de máquinas con su estado.
    """
    # Monitoreo de estado de las máquinas
    print("Monitoreo de Máquinas")
    # Recorre cada máquina en la lista y muestra su estado
    for maquina in maquinas:
        # Imprime el estado de la máquina
        print(f"Máquina {maquina['id']}: {maquina['estado']}")
    # Retorna la lista de máquinas con su estado
    return maquinas

# procedimiento para planificar el mantenimiento preventivo de las máquinas
def planificar_mantenimiento(maquinas):
    """
    Procedimiento para planificar mantenimiento preventivo.
    Verifica cuáles máquinas necesitan mantenimiento y las programa,
    y actualiza su estado a 'mantenimiento asignado'.
    """
    # Planificación de mantenimiento preventivo
    print("Planificación de Mantenimiento Preventivo")
    # Recorre cada máquina para verificar si necesita mantenimiento
    for maquina in maquinas:
        # Convertir estado a minúsculas para estandarizar comprobaciones y eliminar espacios
        if maquina['estado'].lower().strip() == "necesita mantenimiento":
            # Imprime que se está programando mantenimiento para la máquina
            print(f"Programar mantenimiento para la máquina {maquina['id']}")
            # Actualizar el estado de la máquina  a 'mantenimiento programado' denotando que se ha asignado un mantenimiento con el procedimiento
            maquina['estado'] = "mantenimiento programado"
            print(f"Estado actualizado: Máquina {maquina['id']} ahora está en '{maquina['estado']}'")

# Función para analizar el rendimiento de la producción. 
# Recibe una lista de registros de producción y calcula la eficiencia
def analizar_produccion(produccion):
    """
    Función para analizar el rendimiento de la producción.
    Calcula eficiencia en unidades por hora sumando unidades producidas
    y dividiendo entre el tiempo total de operación.
    Retorna la eficiencia calculada.
    """
    print("Análisis de Producción ")
    # Cálculo de eficiencia de producción
    # Cálculo de total de unidades y tiempo
    total_producido = sum(turno['unidades'] for turno in produccion)
    # Suma total de tiempo de operación
    tiempo_total = sum(turno['tiempo_operacion'] for turno in produccion)
    
    # Manejo de división por cero
    if tiempo_total == 0:
        print("No hay tiempo de operación registrado. Eficiencia = 0")
        eficiencia = 0
    else:
        # Cálculo de eficiencia en unidades por hora
        eficiencia = total_producido / tiempo_total
    # Retorna la eficiencia calculada
    return eficiencia

# Procedimiento para ajustar la programación de la producción en función de la demanda
def ajustar_programacion(produccion, demanda):
    """
    Procedimiento para ajustar la programación de la producción en función de la demanda.
    Modifica las unidades de los turnos directamente para acercarse a la demanda.
    No retorna nada.
    """
    print("Ajuste de Programación de Producción")
    
    # Cálculo de producción total actual
    produccion_total = sum(turno['unidades'] for turno in produccion)
    
    # Diferencia entre demanda y producción actual
    diferencia = demanda - produccion_total
    
    # Si la producción ya está alineada con la demanda, no hacer nada
    if diferencia == 0:
        print("Producción ya está alineada con la demanda.")
        return  # No hace nada

    # Ajuste proporcional por turno
    total_unidades = sum(turno['unidades'] for turno in produccion)
    
    # Repartir la diferencia proporcionalmente
    for turno in produccion:
        # Cálculo de proporción
        if total_unidades > 0:
            # Proporción de unidades del turno respecto a la producción total
            proporcion = turno['unidades'] / total_unidades
            # Si la producción es 0, repartir equitativamente
        else:
            proporcion = 1 / len(produccion)  # Repartir equitativamente si todo es 0
        
        # Ajuste por turno (redondeado)
        ajuste = round(proporcion * diferencia)
        # Aplicar ajuste
        turno['unidades'] += ajuste
        
        # Evitar unidades negativas
        if turno['unidades'] < 0:
            turno['unidades'] = 0

    # Mostrar producción total después del ajuste
    produccion_total_ajustada = sum(turno['unidades'] for turno in produccion)
    print(f"Producción total ajustada: {produccion_total_ajustada} unidades (Demanda: {demanda})")
    # Mostrar detalle turno por turno
    print("Detalle de producción por turno después del ajuste:")
    for turno in produccion:
        print(f" - Turno {turno['turno']}: {turno['unidades']} unidades")

# Función principal para ejecutar las operaciones de la fábrica
def main():
    # Lista de máquinas con su estado
    maquinas = [
        {"id": 1, "estado": "operativa"},
        {"id": 2, "estado": "operativa"},
        {"id": 3, "estado": "necesita mantenimiento"},
        {"id": 4, "estado": "operativa"},
        {"id": 5, "estado": "necesita mantenimiento"},
        {"id": 6, "estado": "necesita mantenimiento"},
    ]

    # Registros de producción con unidades producidas y tiempo de operación en horas
    # Producción diaria por turno
    produccion_diaria = [
        {"turno": 1, "unidades": 120, "tiempo_operacion": 8},  # horas
        {"turno": 2, "unidades": 170, "tiempo_operacion": 8},
        {"turno": 3, "unidades": 100, "tiempo_operacion": 8},


    ]

    # Demanda actual del día
    demanda_actual = 350

    # Monitoreo de máquinas
    monitorear_maquinas(maquinas)
    # Planificación de mantenimiento preventivo
    planificar_mantenimiento(maquinas)
    # Análisis de producción

    eficiencia = analizar_produccion(produccion_diaria)
    print(f"Eficiencia de producción: {eficiencia:.2f} unidades/hora")
    # Ajuste de programación de producción según demanda
    ajustar_programacion(produccion_diaria, demanda_actual)

# Punto de entrada
if __name__ == "__main__":
    main()

