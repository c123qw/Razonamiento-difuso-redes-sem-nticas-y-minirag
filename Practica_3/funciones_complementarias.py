import click
import networkx as nx
import matplotlib.pyplot as plt
from procesador_base import abrir_base
def load_base(line, lista_tripletas):
    """
    Carga una nueva base de conocimiento desde un archivo.

    :param line: Comando con la ruta del archivo.
    :param lista_tripletas: Lista de tripletas donde se almacenarán los datos.
    :raises ValueError: Si el comando no incluye la ruta del archivo.
    """
    partes = line.split(" ")
    if len(partes) < 2:
        raise ValueError("El comando 'load' debe incluir la ruta del archivo.")
    ruta = partes[1]

    try:
        click.echo(f'SBC_P3> Cargando "{ruta}" ...')
        abrir_base(ruta, lista_tripletas)
        click.echo(f'SBC_P3> Carga de "{ruta}" ... OK!')
    except FileNotFoundError as e:
        click.echo(f"Error: Archivo no encontrado. {e}")
    except OSError as e:
        click.echo(f"Error del sistema al cargar el archivo: {e}")


def save_base(line, lista_tripletas):
    """
    Guarda la base de conocimiento actual en un archivo.

    :param line: Comando con la ruta del archivo.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    """
    try:
        partes = line.split(" ")
        if len(partes) < 2:
            raise ValueError("El comando 'save' debe incluir la ruta del archivo.")
        ruta = partes[1]
        with open(ruta, "w") as f:
            for tripleta in lista_tripletas:
                linea = (
                    str(tripleta.sujeto)
                    + " "
                    + str(tripleta.verbo)
                    + " "
                    + str(tripleta.predicado)
                    + ".\n"
                )
                f.write(linea)
        click.echo(f'SBC_P3> Guardando base del conocimiento en "{ruta}" ... OK!')
    except OSError as e:
        click.echo(f"Error al guardar la base de conocimiento: {e}")

def mostrar_base(lista_tripletas):
    """
    Muestra todas las tripletas de la base de conocimiento.

    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    """
    click.echo(f"SBC_P3> Mostrando base del conocimiento ... OK!")
    for tripleta in lista_tripletas:
        print(tripleta.sujeto, tripleta.verbo, tripleta.predicado)

def mostrar_comandos():
    """
    Muestra los comandos disponibles al usuario.
    """
    print("SBC_P3> Comandos disponibles:")
    print("     print: Muestra el contenido de la base de conocimiento")
    print(
        "     add <q6:sujeto t6:verbo q6:predicado. >: Añade una afirmación a la base de conocimiento"
    )
    print("     load <ruta_base_de_conocimiento>: Carga una nueva base de conocimiento")
    print("     save <ruta_base_de_conocimiento>: Guarda la base de conocimiento")
    print(
        "     select ? where{ q6:sujeto t6:verbo q6:predicado.  }: Realiza una consulta y muestra sus resultados"
    )
    print('     draw <"nombre.png">: Guarda los resultados anteriores en formato grafo en PNG')
    print("     Pulsa enter para terminar con la ejecución")

def mostrar_resultados(resultados, objetivos):
    """
    Muestra los resultados de una consulta formateados en columnas.

    :param resultados: Lista de resultados de la consulta, separados por '-----' para marcar columnas.
    :param objetivos: Lista de nombres de las columnas.
    """
    # Dividir los resultados en columnas usando '-----' como separador
    columnas = []
    columna_actual = []
    for resultado in resultados:
        if resultado == '-----':
            columnas.append(columna_actual)
            columna_actual = []
        else:
            columna_actual.append(resultado)
    if columna_actual:  # Agregar última columna si no termina con '-----'
        columnas.append(columna_actual)

    # Asegurarse de que el número de columnas coincida con los objetivos
    while len(columnas) < len(objetivos):
        columnas.append([])

    # Calcular la longitud máxima de cada columna
    max_longitudes = [
        max(len(str(item)) for item in columna) if columna else len(objetivo)
        for columna, objetivo in zip(columnas, objetivos)
    ]

    # Imprimir encabezados
    for i, objetivo in enumerate(objetivos):
        print(f"{objetivo.ljust(max_longitudes[i])} | ", end="")
    print()

    # Imprimir separadores
    for max_len in max_longitudes:
        print(f"{'-' * max_len}-|-", end="")
    print()

    # Imprimir filas
    max_filas = max(len(columna) for columna in columnas)
    for fila in range(max_filas):
        for i, columna in enumerate(columnas):
            if fila < len(columna):
                print(f"{str(columna[fila]).ljust(max_longitudes[i])} | ", end="")
            else:
                print(f"{' ' * max_longitudes[i]} | ", end="")
        print()



def generar_grafo(resultados, tripletas_de_busqueda, nombre):
    """
    Genera y muestra un grafo donde los resultados se conectan a las entidades de las condiciones.

    :param resultados: Lista de resultados finales, separados por '-----' para diferentes columnas.
    :param tripletas_de_busqueda: Lista de condiciones (tripletas).
    :param nombre: Nombre del archivo de salida.
    :raises ValueError: Si el nombre del archivo no está en el formato esperado.
    """
    # Verificar nombre del archivo
    partes = nombre.split(" ")
    if len(partes) < 2 or not partes[1].startswith('"') or not partes[1].endswith('"'):
        raise ValueError("El comando 'draw' debe contener un nombre de archivo entre comillas.")

    nombre = partes[1][1:-1]
    print(f"SBC_P3> Exportando grafo a '{nombre}'...")

    try:
        # Crear grafo dirigido
        G = nx.DiGraph()

        # Separar los resultados en columnas según '-----'
        columnas = []
        columna_actual = []
        for resultado in resultados:
            if resultado == '-----':
                columnas.append(columna_actual)
                columna_actual = []
            else:
                columna_actual.append(resultado)
        if columna_actual:
            columnas.append(columna_actual)

        # Asociar resultados con tripletas de búsqueda
        for idx, tripleta in enumerate(tripletas_de_busqueda):
            if idx < len(columnas):
                for resultado in columnas[idx]:
                    if "?" in tripleta.sujeto:
                        G.add_edge(resultado, tripleta.predicado, label=tripleta.verbo)
                    elif "?" in tripleta.predicado:
                        G.add_edge(tripleta.sujeto, resultado, label=tripleta.verbo)
                    elif "?" in tripleta.verbo:
                        G.add_edge(tripleta.sujeto, tripleta.predicado, label=resultado)

        # Generar posición para nodos
        pos = nx.spring_layout(G)

        # Dibujar grafo
        plt.figure(figsize=(10, 8))
        nx.draw(
            G,
            pos,
            with_labels=True,
            node_color="lightblue",
            edge_color="gray",
            node_size=3000,
            font_size=10,
            font_weight="bold",
        )
        edge_labels = nx.get_edge_attributes(G, "label")
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color="red", font_size=8)

        plt.title("Grafo de resultados y condiciones")
        plt.savefig(nombre)
        plt.show()
        print(f"SBC_P3> Exportación completada en '{nombre}' ... OK!")
    except IOError as e:
        print(f"Error al guardar el grafo en '{nombre}': {e}")
