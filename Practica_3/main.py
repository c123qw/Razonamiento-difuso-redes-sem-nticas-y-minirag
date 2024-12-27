import click
from pathlib import Path
import networkx as nx
import matplotlib.pyplot as plt


class Tripleta:
    """
    Representa una tripleta compuesta por un sujeto, verbo, y predicado.

    :param sujeto: El sujeto de la tripleta.
    :param verbo: El verbo de la tripleta.
    :param predicado: El predicado de la tripleta.
    """

    def __init__(self, sujeto, verbo, predicado):
        self.sujeto = sujeto
        self.verbo = verbo
        self.predicado = predicado


@click.command()
@click.argument("rutas", nargs=-1, type=click.Path(exists=True), required=False)
@click.option("--script", default=None, help="Script file")
def ejecutar(rutas, script):
    """
    Punto de entrada principal del programa. Carga bases de conocimiento desde rutas dadas, ejecuta un script,
    y permite procesar comandos interactivos.

    :param rutas: Rutas de archivos de bases de conocimiento.
    :param script: Ruta del archivo de comandos a ejecutar.
    """
    lista_tripletas = []
    for ruta in rutas:
        click.echo(f'SBC_P3> Cargando "{ruta}" ... OK!')
        abrir_base(ruta, lista_tripletas)

    click.echo(f"SBC_P3> Ejecutando script {script} ... ")
    comandos = abrir_comandos(script)
    procesar_fichero_comandos(comandos, lista_tripletas)

    mostrar_comandos()
    instruccion = input("SBC_P3> ")
    procesar_comando(instruccion, lista_tripletas)


def abrir_comandos(script):
    """
    Lee el archivo de comandos y retorna su contenido.

    :param script: Ruta del archivo de comandos.
    :return: Contenido del archivo como texto.
    """
    fichero = Path(script)
    comandos = fichero.read_text()
    return comandos


def abrir_base(ruta, lista_tripletas):
    """
    Carga el contenido de una base de conocimiento y la procesa.

    :param ruta: Ruta del archivo de la base de conocimiento.
    :param lista_tripletas: Lista donde se almacenan las tripletas procesadas.
    """
    fichero = Path(ruta)
    texto = fichero.read_text()
    procesar_base(texto, lista_tripletas)


def procesar_base(texto, lista_tripletas):
    """
    Procesa el texto de una base de conocimiento y lo convierte en tripletas.

    :param texto: Texto de la base de conocimiento.
    :param lista_tripletas: Lista donde se almacenan las tripletas procesadas.
    """
    sujeto_actual = None
    for line in texto.split("\n"):
        line = line.strip()
        if line.startswith("#") or not line:
            continue
        tipo = line[0:2]
        if tipo == "q6":
            sujeto_actual, verbo, predicado = procesar_afirmacion(line, lista_tripletas)
        elif tipo == "t6" or tipo == "wdt" or tipo == "wd":
            l = line.split(" ")
            verbo = l[0]
            predicado = l[1][:-1]

        lista_tripletas.append(Tripleta(sujeto_actual, verbo, predicado))


def procesar_fichero_comandos(comandos, lista_tripletas):
    """
    Procesa el fichero comandos.txt de comandos y los ejecuta.

    :param comandos: Texto con los comandos a procesar.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    """
    tripletas_de_busqueda = []
    select = []
    resultados = set()
    for comando in comandos.split("\n"):
        if "load" in comando:
            load_base(comando, lista_tripletas)
        elif "draw" in comando:
            generar_grafo(resultados, tripletas_de_busqueda, comando)
        procesar_consulta(
            comando, select, tripletas_de_busqueda, lista_tripletas, resultados
        )


def procesar_consulta(
    comando, select, tripletas_de_busqueda, lista_tripletas, resultados
):
    """
    Procesa una consulta sobre la base de conocimiento.

    :param comando: Consulta en formato string.
    :param select: Lista de objetivos de la consulta.
    :param tripletas_de_busqueda: Lista de condiciones de búsqueda.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    :param resultados: Conjunto donde se almacenan los resultados.
    """
    if "select" in comando:
        conseguir_objetivo(comando, select)
    elif comando.endswith("."):
        conseguir_condiciones(comando, tripletas_de_busqueda)
    elif "}" in comando:
        for objetivo in select:
            busqueda(objetivo, tripletas_de_busqueda, lista_tripletas, resultados)
        mostrar_resultados(resultados, select)


def conseguir_objetivo(comando, select):
    """
    Extrae los objetivos de una consulta y los agrega a la lista `select`.

    :param comando: Consulta en formato string.
    :param select: Lista de objetivos a completar.
    """
    partes = comando.split("select")[1].strip()
    if "," in partes:
        for elem in partes.split(","):
            select.append(elem.strip())
    else:
        select.append(partes)
    return select


def conseguir_condiciones(comando, tripletas_de_busqueda):
    """
    Extrae las condiciones de una consulta y las almacena como tripletas.

    :param comando: Consulta en formato string.
    :param tripletas_de_busqueda: Lista donde se agregan las condiciones.
    """
    partes = comando.strip(".").split()
    sujeto = partes[0]
    verbo = partes[1]
    predicado = partes[2]
    tripletas_de_busqueda.append(Tripleta(sujeto, verbo, predicado))


# Continúa escribiendo los docstrings para las demás funciones siguiendo este estilo.


def busqueda(objetivo, condiciones, lista_tripletas, resultados):
    """
    Realiza una búsqueda en la base de conocimiento según las condiciones dadas y
    agrega los resultados al conjunto de resultados.

    :param objetivo: El elemento que se desea buscar.
    :param condiciones: Lista de condiciones (tripletas) para la búsqueda.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    :param resultados: Conjunto donde se almacenan los resultados.
    """
    conjuntos_condiciones = [set() for _ in condiciones]

    for tripleta in lista_tripletas:

        for cd, condicion in enumerate(condiciones):
            if objetivo == condicion.sujeto:
                pos1 = 0
            elif objetivo == condicion.verbo:
                pos1 = 1
            elif objetivo == condicion.predicado:
                pos1 = 2
            else:
                continue

            if pos1 == 0:  # Sujeto
                tripleta_pos1 = tripleta.predicado
                condicion_pos1 = condicion.predicado
                tripleta_pos2 = tripleta.verbo
                condicion_pos2 = condicion.verbo
            elif pos1 == 1:  # Verbo
                tripleta_pos1 = tripleta.sujeto
                condicion_pos1 = condicion.sujeto
                tripleta_pos2 = tripleta.predicado
                condicion_pos2 = condicion.predicado
            elif pos1 == 2:  # Predicado
                tripleta_pos1 = tripleta.verbo
                condicion_pos1 = condicion.verbo
                tripleta_pos2 = tripleta.sujeto
                condicion_pos2 = condicion.sujeto

            else:
                break

            if (
                (tripleta_pos1 == condicion_pos1 and tripleta_pos2 == condicion_pos2)
                or (tripleta_pos1 == condicion_pos1 and "?" in condicion_pos2)
                or (tripleta_pos2 == condicion_pos2 and "?" in condicion_pos1)
            ):
                if pos1 == 0:
                    conjuntos_condiciones[cd].add(tripleta.sujeto)
                elif pos1 == 1:
                    conjuntos_condiciones[cd].add(tripleta.verbo)
                elif pos1 == 2:
                    conjuntos_condiciones[cd].add(tripleta.predicado)

    resultados_finales = conjuntos_condiciones[0]
    for conjunto in conjuntos_condiciones[1:]:
        resultados_finales = resultados_finales.intersection(conjunto)
    for resultado in resultados_finales:
        resultados.add(resultado)


def mostrar_base(lista_tripletas):
    """
    Muestra todas las tripletas de la base de conocimiento.

    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    """
    click.echo(f"SBC_P3> Mostrando base del conocimiento ... OK!")
    for tripleta in lista_tripletas:
        print(tripleta.sujeto, tripleta.verbo, tripleta.predicado)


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


def procesar_comando(instruccion, lista_tripletas):
    """
    Procesa comandos ingresados por el usuario de manera interactiva.

    :param instruccion: Comando ingresado por el usuario.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    """
    resultado = "No"
    consulta = False
    mostrar_comandos()
    while resultado[0:2] == "No":
        if len(instruccion) > 0:
            if "print" in instruccion:
                mostrar_base(lista_tripletas)
                instruccion = input("SBC_P3> ")

            elif "add" in instruccion:
                line = instruccion[4:]
                click.echo(
                    f"SBC_P3> Añadiendo afirmación a la base de conocimiento ... OK!"
                )
                s, v, p = procesar_afirmacion(line, lista_tripletas)
                lista_tripletas.append(
                    Tripleta(s, v, p)
                )
                instruccion = input("SBC_P3> ")

            elif "load" in instruccion:
                load_base(instruccion, lista_tripletas)
                instruccion = input("SBC_P3> ")

            elif "draw" in instruccion:
                if not consulta:
                    print(
                        "SBC_P3> No se ha generado ninguna consulta por lo tanto no se puede generar el grafo"
                    )
                else:
                    generar_grafo(resultados, tripletas_de_busqueda, instruccion)

                instruccion = input("SBC_P3> ")

            elif "save" in instruccion:
                save_base(instruccion, lista_tripletas)
                instruccion = input("SBC_P3> ")

            elif "select" in instruccion:
                consulta = True
                consulta_formateada = formatear_consulta(instruccion)
                tripletas_de_busqueda = []
                select = []
                resultados = set()
                print(consulta_formateada)
                for line in consulta_formateada.splitlines():
                    procesar_consulta(
                        line, select, tripletas_de_busqueda, lista_tripletas, resultados
                    )
                instruccion = input("SBC_P3> ")
            else:
                print("Instrucción no válida")
                instruccion = input("SBC_P3> ")
            mostrar_comandos()
        else:
            print("La ejecución se ha terminado")
            resultado = "Si"


def formatear_consulta(consulta):
    """
    Formatea una consulta de tipo SPARQL-like para su procesamiento.

    :param consulta: Consulta en formato string.
    :return: Consulta formateada.
    """
    partes = consulta.split("where")
    select = partes[0].strip()
    where = partes[1].strip()
    condiciones = where.strip("{}").split(".")

    condiciones = [condicion.strip() for condicion in condiciones if condicion.strip()]

    consulta_formateada = f"{select}\nwhere\n"
    for condicion in condiciones:
        consulta_formateada += f"    {condicion} .\n"
    consulta_formateada += "}"

    return consulta_formateada


def procesar_afirmacion(line, lista_tripletas):
    """
    Procesa una afirmación y la agrega como tripleta a la base de conocimiento.

    :param line: Línea con la afirmación en formato string.
    :param lista_tripletas: Lista donde se agrega la tripleta.
    :return: Sujeto, verbo y predicado de la afirmación.
    """
    l = line.split(" ")
    sujeto = l[0]
    verbo = l[1]
    predicado = l[2][:-1]
    return sujeto, verbo, predicado


def load_base(line, lista_tripletas):
    """
    Carga una nueva base de conocimiento desde un archivo.

    :param line: Comando con la ruta del archivo.
    :param lista_tripletas: Lista de tripletas donde se almacenarán los datos.
    """
    ruta = line.split(" ")[1]
    click.echo(f'SBC_P3> Cargando "{ruta}" ... OK!')
    abrir_base(ruta, lista_tripletas)


def save_base(line, lista_tripletas):
    """
    Guarda la base de conocimiento actual en un archivo.

    :param line: Comando con la ruta del archivo.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    """
    ruta = line.split(" ")[1]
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

    click.echo(f'SBC_P3> Guardando base del conocimiento en "{line}" ... OK!')


def mostrar_comandos():
    """
    Muestra los comandos disponibles al usuario.
    """
    print("SBC_P3> Comandos disponibles:")
    print("     print: Muestra el contenido de la base de conocimiento")
    print(
        "     add <q6:sujeto t6:verbo q6:predicado>: Añade una afirmación a la base de conocimiento"
    )
    print("     load <ruta_base_de_conocimiento>: Carga una nueva base de conocimiento")
    print("     save <ruta_base_de_conocimiento>: Guarda la base de conocimiento")
    print(
        "     select ? where{ q6:sujeto t6:verbo q6:predicado.  }: Realiza una consulta y muestra sus resultados"
    )
    print('     draw <"nombre.png">: Guarda los resultados anteriores en formato grafo en PNG')
    print("     Pulsa enter para terminar con la ejecución")


def generar_grafo(resultados, tripletas_de_busqueda, nombre):
    """
    Genera y muestra un grafo donde los resultados se conectan a las entidades de las condiciones.

    :param resultados: Set con los resultados finales de la consulta.
    :param tripletas_de_busqueda: Lista de condiciones (tripletas).
    """
    nombre = nombre.split(" ")[1][1:-1]
    click.echo(f"SBC_P3> Exportando grafo a '{nombre}'... OK!")
    G = nx.DiGraph()

    # Añadir nodos y aristas basados en los resultados y las tripletas de búsqueda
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

    # Mostrar el grafo en pantalla
    plt.title("Grafo de resultados y condiciones")
    plt.savefig(f"{nombre}")
    plt.show()


if __name__ == "__main__":
    ejecutar()
