
import random

# funciones y procedimientos

# Función para leer datos de sensores, esta funcion simula la lectura de sensores con valores aleatorios
def leer_sensores():
    """
    Función para leer datos de sensores de proximidad y cámaras.
    Simula la captura de información del entorno del vehículo.
    Retorna un diccionario con distancias y presencia de obstáculos.
    """
    print("Leyendo datos de sensores...")
    # Simulación: valores aleatorios como ejemplo
    datos = {
        "distancia_frontal": random.randint(1, 100),   # metros
        "distancia_lateral": random.randint(1, 100),
        "obstaculo": random.choice([True, False])      # presencia de obstáculo
    }
    print(f"Datos sensores -> {datos}")
    return datos


# Procedimiento para calcular la ruta óptima no retorna valor solo calcula una ruta simple entre dos puntos

def calcular_ruta_optima(origen, destino):
    """
    Procedimiento para calcular la ruta óptima entre origen y destino.
    Aquí se simplifica, pero en un sistema real se aplicaría un algoritmo
    de rutas (p. ej. Dijkstra, A*, etc.).
    """
    print(f"Calculando ruta óptima desde {origen} hasta {destino}...")
    # Simulación de ruta
    ruta = [origen, "Punto intermedio A", "Punto intermedio B", destino]
    print(f"Ruta calculada: {ruta}")



# Función para detectar y evitar obstáculos

def evitar_obstaculos(sensores, ruta):
    # 
    if not ruta:  # Caso 1: Si la ruta está vacía o es None
        return ['Punto A', 'Punto B']
    elif sensores['obstaculo']:  # Caso 2: Si hay obstáculo
        # Simulación de ajuste de ruta
        ruta_nueva = ruta.copy()
        print("⚠️ Ajustando ruta para evitar obstáculo...")
        ruta_nueva.insert(-1, "Desvío temporal")
        return ruta_nueva
    else:  # Caso 3: Si no hay obstáculo
        return ruta


# Procedimiento para ajustar la velocidad

def ajustar_velocidad(condiciones_trafico):
    """
    Procedimiento para ajustar la velocidad según las condiciones del tráfico.
    Recibe un parámetro de tráfico: 'fluido', 'moderado', 'congestionado'.
    solo muestra la acción tomada.
    """
    if condiciones_trafico == "fluido":
        velocidad = 80  # km/h
    elif condiciones_trafico == "moderado":
        velocidad = 50
    else:
        velocidad = 20
    print(f"Velocidad ajustada a {velocidad} km/h según tráfico '{condiciones_trafico}'")


# Función principal del sistema de navegación

def main():
    # Punto de partida y destino
    origen = "Punto A"
    destino = "Punto B"

    # Lectura de sensores
    sensores = leer_sensores()

    # Calcular ruta
    ruta = calcular_ruta_optima(origen, destino)

    # Verificar y evitar obstáculos
    ruta_ajustada = evitar_obstaculos(sensores, ruta)
    print(f"Ruta final: {ruta_ajustada}")

    # Ajustar velocidad en función del tráfico
    condiciones_trafico = random.choice(["fluido", "moderado", "congestionado"])
    ajustar_velocidad(condiciones_trafico)

# Punto de entrada
if __name__ == "__main__":
    main()
