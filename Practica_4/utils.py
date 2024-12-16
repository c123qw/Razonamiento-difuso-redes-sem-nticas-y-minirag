def guardar_mapeo(archivo, mapeo):
    """
    Guarda el mapeo en un archivo como texto.

    Args:
        archivo (str): Ruta del archivo donde guardar el mapeo.
        mapeo (str): Texto del mapeo que será guardado.
    """
    with open(archivo, "w") as f:
        f.write(mapeo)


def cargar_mapeo(archivo):
    """
    Carga el mapeo desde un archivo de texto.

    Args:
        archivo (str): Ruta del archivo desde el que cargar el mapeo.

    Returns:
        str: Texto del mapeo cargado.
    """
    with open(archivo, "r") as f:
        mapeo = f.read()
        return mapeo


def mostrar_mapeo(mapeo):
    print(mapeo)
