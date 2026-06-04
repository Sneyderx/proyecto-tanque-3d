import numpy as np

def f_numpy(X, Y):
    """Función para el cálculo numérico y renderizado de la malla (Numpy)"""
    return 5 + 0.5 * np.sin(X) * np.cos(Y)

def resolver_analiticamente(R_valor):
    """
    Calcula analíticamente el volumen base utilizando el principio de simetría 
    validado matemáticamente, evitando errores de conversión de tipos complejos.
    """
    # V = integral_double(5 * r * dr * dtheta)
    # Integral respecto a r de 0 a R: 2.5 * R^2
    integral_r = 2.5 * (R_valor ** 2)
    
    # Integral respecto a theta de 0 a 2*pi: 2.5 * R^2 * 2 * pi = 5 * pi * R^2
    volumen_exacto = integral_r * 2 * np.pi
    
    return float(volumen_exacto)

def calcular_malla_simulacion(R, num_puntos=80):
    """Genera la geometría tridimensional optimizada para el renderizado"""
    r = np.linspace(0, R, num_puntos)
    theta = np.linspace(0, 2 * np.pi, num_puntos)
    R_mesh, Theta_mesh = np.meshgrid(r, theta)

    X = R_mesh * np.cos(Theta_mesh)
    Y = R_mesh * np.sin(Theta_mesh)
    Z_fondo = f_numpy(X, Y)
    
    return X, Y, Z_fondo