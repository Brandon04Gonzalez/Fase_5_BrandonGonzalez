# Solución al Problema 1: Evaluar el nivel de compromiso de sesiones de clientes
# Paso final: solución revisada para el informe de compromiso

# Datos Iniciales: matriz con al menos 5 filas [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 150, 5],
    [104, 320, 9],
    [105, 75, 3],
    [106, 200, 10]
]

# Paso 1: datos y estructura base


def clasificar_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso según la duración y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    if duracion < 60 or clics < 3:
        return "Bajo"
    return "Medio"

# Paso 2: función de clasificación completa


def generar_informe(sesiones):
    """Genera un informe con el ID del cliente y su clasificación de compromiso."""
    informe = []
    for sesion in sesiones:
        cliente_id, duracion, clics = sesion
        clasificacion = clasificar_compromiso(duracion, clics)
        informe.append((cliente_id, clasificacion))
    return informe


def imprimir_informe(informe):
    """Muestra el informe en pantalla."""
    print("Informe de compromiso de sesiones")
    print("ID Cliente | Clasificación")
    print("-----------|--------------")
    for cliente_id, clasificacion in informe:
        print(f"{cliente_id:^10} | {clasificacion}")


if __name__ == "__main__":
    informe = generar_informe(sesiones)
    imprimir_informe(informe)
