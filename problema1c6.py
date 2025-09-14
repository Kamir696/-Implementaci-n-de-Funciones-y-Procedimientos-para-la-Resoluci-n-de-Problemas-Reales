
from datetime import datetime  # Para manejar fecha y hora
import random                 # Para generar datos aleatorios (temperatura, hora, ocupación)

# Funciones y procedimientos
# Función para leer datos de sensores de temperatura
def leer_sensores(zonas, datos):
    """
    Simula la lectura de sensores de temperatura interior y exterior en cada zona.
    Guarda ocupación, fecha y hora de lectura también.
    """
    for zona in zonas:
            # Genera temperatura interior aleatoria entre 18 y 30 °C
            temp_interior = round(random.uniform(18, 30), 1)
            # Genera temperatura exterior aleatoria entre 10 y 35 °C
            temp_exterior = round(random.uniform(10, 35), 1)

            # Genera hora de lectura aleatoria
            hora = random.randint(0, 23)
            minuto = random.randint(0, 59)
            segundo = random.randint(0, 59)
            hora_lectura = f"{hora:02d}:{minuto:02d}:{segundo:02d}"  # Formato HH:MM:SS

            # Simula ocupación aleatoria: True = zona ocupada, False = desocupada
            ocupada = random.choice([True, False])

            # Guarda todos los datos en el diccionario "datos" usando la zona como clave
            datos[zona] = {
                "temp_interior": temp_interior,
                "temp_exterior": temp_exterior,
                "fecha": datetime.now().date(),  # Fecha actual
                "hora": hora,                     # Hora en formato 0-23
                "hora_lectura": hora_lectura,    # Hora de lectura como string
                "ocupada": ocupada
            }

    return datos  # Devuelve el diccionario completo con todos los datos de las zonas

# Función para calcular la temperatura óptima en cada zona
def calcular_temperatura_optima(info):
    """
    Calcula la temperatura óptima según ocupación, hora y temperatura exterior.
    """
    # Ajuste según ocupación y horario laboral
    if info["ocupada"]:
        # Horario laboral (8 AM a 6 PM)
        base = 22 if 8 <= info["hora"] <= 18 else 20
    else:
        # Fuera del horario laboral o desocupada
        base = 18  # Ahorro energético si la zona está desocupada

    # Ajuste adicional según temperatura exterior
    if info["temp_exterior"] > 28:
        base -= 1  # Reducir temperatura si hace mucho calor afuera
    elif info["temp_exterior"] < 15:
        base += 1  # Aumentar temperatura si hace mucho frío afuera

    return base  # Retorna la temperatura óptima calculada

# Procedimiento para enviar señales de ajuste al sistema de calefacción/refrigeración
def enviar_senal_ajuste(zona, info, temp_optima):
    # Envía señal para ajustar la temperatura en la zona dada
    actual = info["temp_interior"]
    # Solo ajusta si la zona está ocupada
    if not info["ocupada"]:
        # Zona desocupada: no se realiza ajuste
        print(f"[{zona}] Zona desocupada: no se realiza ajuste (int: {actual}°C, ext: {info['temp_exterior']}°C)")
        return  # salir de la función si no hay ocupación
    # Ajuste de temperatura
    # Si la temperatura actual es mayor que la óptima, se activa el enfriamiento
    if actual > temp_optima:
        print(f"[{zona}] Enfriando... (interior: {actual}°C, exterior: {info['temp_exterior']}°C → óptima: {temp_optima}°C)")
    # Si la temperatura actual es menor que la óptima, se activa la calefacción
    elif actual < temp_optima:
        print(f"[{zona}] Calentando... (interior: {actual}°C, exterior: {info['temp_exterior']}°C → óptima: {temp_optima}°C)")
    # Si la temperatura actual es igual a la óptima, no se realiza ningún ajuste    
    else:
        print(f"[{zona}] Temperatura ideal alcanzada ({actual}°C).")

# Función para registrar y analizar el consumo de energía
def procesar_y_registrar_consumo(datos,consumo):
    """
    Procesa todas las zonas: ajusta temperatura, registra consumo
    y muestra resumen final.
    """
    # Variables para resumen
    gasto_total = 0       # Inicializa el gasto total
    resultados = []       # Lista para almacenar resultados individuales

    for zona, info in datos.items():
        # Información básica de la zona
        print(f"\nZona: {zona} | Ocupada: {info['ocupada']} | Hora: {info['hora_lectura']} | Fecha: {info['fecha']}")

        # Calcula temperatura óptima usando la función modular
        temp_optima = calcular_temperatura_optima(info)

        # Envía señal de ajuste (solo ajusta si la zona está ocupada)
        enviar_senal_ajuste(zona, info, temp_optima)

        # Registrar consumo solo si la zona está ocupada
        if info["ocupada"]:
            diferencia = abs(info["temp_interior"] - temp_optima)
            gasto = diferencia * 0.5  # kWh ficticio
            consumo.setdefault(zona, []).append(gasto)

            total = sum(consumo[zona])
            promedio = total / len(consumo[zona])
            print(f"[{zona}] Consumo registrado: {gasto:.2f} kWh | Total: {total:.2f} kWh | Promedio: {promedio:.2f} kWh")
            resultados.append((zona, temp_optima, gasto))
            gasto_total += gasto
        else:
            print(f"[{zona}] Sin consumo porque la zona está desocupada.")
        
        

    # Resumen final
    print("Resumen final por zona:")
    for zona, temp_opt, gasto in resultados:
        print(f" - {zona}: T. óptima {temp_opt}°C | Último gasto {gasto:.2f} kWh")

    #print(f"Gasto total en todas las zonas: {gasto_total:.2f} kWh")
    return gasto_total  # Retorna el gasto total acumulado del edificio

def main():
    # Zonas del edificio
    zonas = ["Oficina", "Laboratorio", "Sala de Reuniones"]
    # Registros para datos y consumo
    entrada_sensores = {}
    registro_consumo = {}
    # Leer datos de sensores
    datos = leer_sensores(zonas, entrada_sensores)
    # Procesar datos, ajustar temperaturas y registrar consumo
    gasto_total = procesar_y_registrar_consumo(datos, registro_consumo)
    # Mostrar gasto total del edificio
    print(f"Gasto total del edificio: {gasto_total:.2f} kWh")

if __name__ == "__main__":
    main()