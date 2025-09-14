

import random


# Función para leer sensores de humedad del suelo
# Lee datos simulados de sensores de humedad en diferentes secciones del campo
def leer_sensores_suelo(secciones, datos):
    """
    Simula lectura de sensores de humedad en cada sección del campo.
    Retorna un diccionario con humedad (%) por sección.
    """
    for sec in secciones:
        humedad = round(random.uniform(10, 80), 1)  # humedad en %
        datos[sec] = {"humedad": humedad}
    print("Datos de humedad del suelo:", datos)
    return datos

# Función para consultar previsiones meteorológicas
# Simula consulta de previsión meteorológica (aleatoria)
def consultar_prevision():
    """
    Simula consulta de previsión meteorológica.
    Retorna True si se espera lluvia, False si no.
    """
    lluvia = random.choice([True, False])
    print("Previsión de lluvia:", "Sí" if lluvia else "No")
    return lluvia

# Procedimiento para calcular cantidad óptima de riego
# Calcula riego basado en humedad del suelo y previsión de lluvia
def calcular_riego_optimo(datos_suelo, lluvia_esperada, riego):
    """
    Calcula riego óptimo en litros por sección según humedad y lluvia.
    Retorna un diccionario con litros de riego por sección.
    """
    for sec, info in datos_suelo.items():
        humedad = info['humedad']
        # Base de riego según humedad: más bajo = más riego
        if humedad < 30:
            base = 10
        elif humedad < 50:
            base = 5
        else:
            base = 2
        
        # Reducir riego si se espera lluvia
        if lluvia_esperada:
            base *= 0.5
        
        riego[sec] = round(base, 1)
    print("Riego óptimo calculado por sección:", riego)



# Función para controlar las válvulas de riego
# Simula apertura de válvulas según riego calculado
def controlar_valvulas(riego):
    """
    Simula apertura de válvulas según riego calculado.
    """
    print("Activando válvulas de riego:")
    for sec, litros in riego.items():
        if litros > 0:
            print(f" - Sección {sec}: regando {litros} litros")
        else:
            print(f" - Sección {sec}: no requiere riego")




def main():
    mediciones_humedad = {}
    datos_riego = {}
    secciones = ["Sector A", "Sector B", "Sector C"]
    
    # 1. Leer sensores de humedad
    datos_suelo = leer_sensores_suelo(secciones, mediciones_humedad)
    
    # 2. Consultar previsión meteorológica
    lluvia_esperada = consultar_prevision()
    
    # 3. Calcular riego óptimo
    calcular_riego_optimo(datos_suelo, lluvia_esperada, datos_riego)

    # 4. Controlar válvulas
    controlar_valvulas(datos_riego)

# Punto de entrada

if __name__ == "__main__":
    main()
