from modelo_matematico import resolver_analiticamente, calcular_malla_simulacion
from simulacion_3d import ejecutar_simulacion

def main():
    # Dimensión física asignada al tanque cilíndrico
    RADIO_TANQUE = 2.0  # metros
    
    # 1. Ejecutar y mostrar la solución analítica paso a paso exigida por la rúbrica
    volumen_exacto = resolver_analiticamente(RADIO_TANQUE)
    
    # 2. Generar matrices de coordenadas discretas
    X, Y, Z_fondo = calcular_malla_simulacion(RADIO_TANQUE)
    
    # 3. Lanzar la interfaz interactiva optimizada y animada
    ejecutar_simulacion(X, Y, Z_fondo, volumen_exacto, RADIO_TANQUE)

if __name__ == "__main__":
    main()