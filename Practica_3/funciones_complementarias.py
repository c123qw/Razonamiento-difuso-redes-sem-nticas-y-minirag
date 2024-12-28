import click
import networkx as nx
import matplotlib.pyplot as plt
from procesador_base import abrir_base
def load_base(line, lista_tripletas):
    """
    Carga una nueva base de conocimiento desde un archivo.

    :param line: Comando con la ruta del archivo.
    :param lista_tripletas: Lista de tripletas donde se almacenarán los datos.
    """
    try:
        partes = line.split(" ")
        if len(partes) < 2:
            raise ValueError("El comando 'load' debe incluir la ruta del archivo.")
        ruta = partes[1]
        click.echo(f'SBC_P3> Cargando "{ruta}" ... OK!')
        abrir_base(ruta, lista_tripletas)
    except Exception as e:
        click.echo(f"Error al cargar la base de conocimiento: {e}")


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
    except Exception as e:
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
    try:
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
    except Exception as e:
        click.echo(f"Error al mostrar los comandos: {e}")

def mostrar_resultados(resultados, objetivos):
    """
    Muestra los resultados de una consulta formateados en columnas.

    :param resultados: Conjunto de resultados de la consulta.
    :param objetivos: Lista de objetivos de la consulta.
    """
    longitud_maxima = (
        max(len(resultado) for resultado in resultados) if resultados else 0
    )
    for objetivo in objetivos:
        if longitud_maxima == 0:
            longitud_maxima = len(objetivo)
        print(f"{objetivo}", end="")
        print(" " * (longitud_maxima - len(objetivo)), "|", end="")
    print("")
    print("-" * (longitud_maxima + 1), "|", sep="")
    for resultado in resultados:
        print(f"{resultado}", end="")
        print(" " * (longitud_maxima - len(resultado)), "|")


def generar_grafo(resultados, tripletas_de_busqueda, nombre):
    """
    Genera y muestra un grafo donde los resultados se conectan a las entidades de las condiciones.

    :param resultados: Set con los resultados finales de la consulta.
    :param tripletas_de_busqueda: Lista de condiciones (tripletas).
    """
    try:
        nombre = nombre.split(" ")[1][1:-1]
        click.echo(f"SBC_P3> Exportando grafo a '{nombre}'... OK!")
        G = nx.DiGraph()

        for resultado in resultados:
            for tripleta in tripletas_de_busqueda:
                if "?" in tripleta.sujeto:
                    G.add_edge(resultado, tripleta.predicado, label=tripleta.verbo)
                elif "?" in tripleta.predicado:
                    G.add_edge(resultado, tripleta.sujeto, label=tripleta.verbo)

        pos = nx.spring_layout(G)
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
        nx.draw_networkx_edge_labels(
            G, pos, edge_labels=edge_labels, font_color="red", font_size=8
        )

        plt.title("Grafo de resultados y condiciones")
        plt.savefig(f"{nombre}")
        plt.show()
    except Exception as e:
        click.echo(f"Error al generar el grafo: {e}")
