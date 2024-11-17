# Press the green button in the gutter to run the script.
import click
from pathlib import Path
import networkx as nx
import matplotlib.pyplot as plt


class Tripleta:
    def __init__(self, sujeto, verbo, predicado):
        self.sujeto = sujeto
        self.verbo = verbo
        self.predicado = predicado


@click.command()
@click.argument("rutas", nargs=-1, type=click.Path(exists=True), required=False)
@click.option("--script", default=None, help="Script file")
def ejecutar(rutas, script):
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
    fichero = Path(script)
    comandos = fichero.read_text()
    return comandos


def abrir_base(ruta, lista_tripletas):
    fichero = Path(ruta)
    texto = fichero.read_text()
    procesar_base(texto, lista_tripletas)


def procesar_base(texto, lista_tripletas):
    sujeto_actual = None
    for line in texto.split("\n"):
        line = line.strip()
        if line.startswith("#") or not line:
            continue
        tipo = line[0:2]
        if tipo == "q6":
            sujeto_actual, verbo, predicado = procesar_afirmacion(line, lista_tripletas)
        elif tipo == "t6":
            l = line.split(" ")
            verbo = l[0]
            predicado = l[1][:-1]

        lista_tripletas.append(Tripleta(sujeto_actual, verbo, predicado))


def procesar_fichero_comandos(comandos, lista_tripletas):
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
    if "select" in comando:
        conseguir_objetivo(comando, select)
    elif comando.endswith("."):
        conseguir_condiciones(comando, tripletas_de_busqueda)
    elif "}" in comando:
        for objetivo in select:
            busqueda(objetivo, tripletas_de_busqueda, lista_tripletas, resultados)
        mostrar_resultados(resultados, select)


def conseguir_objetivo(comando, select):
    partes = comando.split("select")[1].strip()
    if "," in partes:
        for elem in partes.split(","):
            select.append(elem.strip())
    else:
        select.append(partes)
    return select


def conseguir_condiciones(comando, tripletas_de_busqueda):
    partes = comando.strip(".").split()
    sujeto = partes[0]
    verbo = partes[1]
    predicado = partes[2]
    tripletas_de_busqueda.append(Tripleta(sujeto, verbo, predicado))


def busqueda(objetivo, condiciones, lista_tripletas, resultados):
    # Crear una lista de conjuntos para almacenar los resultados de cada condición
    conjuntos_condiciones = [set() for _ in condiciones]

    # Iterar sobre las tripletas
    for tripleta in lista_tripletas:
        # Iterar sobre todas las condiciones
        for cd, condicion in enumerate(condiciones):
            # Determinar la posición (sujeto, verbo, predicado) para la condición
            if objetivo == condicion.sujeto:
                pos1 = 0
            elif objetivo == condicion.verbo:
                pos1 = 1
            elif objetivo == condicion.predicado:
                pos1 = 2

            # Dependiendo de la posición de la condición, asignar las comparaciones
            if pos1 == 0:  # Si la condición es sobre el sujeto
                tripleta_pos1 = tripleta.predicado
                condicion_pos1 = condicion.predicado
                tripleta_pos2 = tripleta.verbo
                condicion_pos2 = condicion.verbo
            elif pos1 == 1:  # Si la condición es sobre el verbo
                tripleta_pos1 = tripleta.sujeto
                condicion_pos1 = condicion.sujeto
                tripleta_pos2 = tripleta.predicado
                condicion_pos2 = condicion.predicado
            elif pos1 == 2:  # Si la condición es sobre el predicado
                tripleta_pos1 = tripleta.verbo
                condicion_pos1 = condicion.verbo
                tripleta_pos2 = tripleta.sujeto
                condicion_pos2 = condicion.sujeto
            else:
                break

            # Verificar si la tripleta cumple con la condición
            if tripleta_pos1 == condicion_pos1 and tripleta_pos2 == condicion_pos2:
                if pos1 == 0:
                    conjuntos_condiciones[cd].add(tripleta.sujeto)
                elif pos1 == 1:
                    conjuntos_condiciones[cd].add(tripleta.verbo)
                elif pos1 == 2:
                    conjuntos_condiciones[cd].add(tripleta.predicado)

    # Realizar la intersección de todos los conjuntos de condiciones
    resultados_finales = conjuntos_condiciones[0]
    for conjunto in conjuntos_condiciones[1:]:
        resultados_finales = resultados_finales.intersection(conjunto)

    # Agregar los resultados finales a la lista de resultados
    for resultado in resultados_finales:
        resultados.add(resultado)


def mostrar_base(lista_tripletas):
    click.echo(f"SBC_P3> Mostrando base del conocimiento ... OK!")
    for tripleta in lista_tripletas:
        print(tripleta.sujeto, tripleta.verbo, tripleta.predicado)


def mostrar_resultados(resultados, objetivos):
    longitud_maxima = 0
    for resultado in resultados:
        if len(resultado) > longitud_maxima:
            longitud_maxima = len(resultado)
    for objetivo in objetivos:
        print(f"{objetivo}", end="")
        print(" " * (longitud_maxima - len(objetivo)), "|", end="")
    print("")
    print("-" * (longitud_maxima + 1), "|", sep="")
    for resultado in resultados:
        print(f"{resultado}", end="")
        print(" " * (longitud_maxima - len(resultado)), "|")


def procesar_comando(instruccion, lista_tripletas):
    resultado = "No"
    consulta = False
    while resultado[0:2] == "No":
        mostrar_comandos()
        if len(instruccion) > 0:
            if "print" in instruccion:
                mostrar_base(lista_tripletas)
                instruccion = input("SBC_P3> ")

            elif "add" in instruccion:
                line = instruccion[4:]
                lista_tripletas.append(
                    Tripleta(procesar_afirmacion(line, lista_tripletas))
                )
                instruccion = input("SBC_P3> ")

            elif "load" in instruccion:
                load_base(instruccion, lista_tripletas)
                instruccion = input("SBC_P3> ")

            elif 'draw' in instruccion:
                if not consulta:
                    instruccion = input("SBC_P3> No se ha generado ninguna consulta por lo tanto no se puede generar el grafo")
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
        else:
            print("La ejecucución se ha terminado")
            resultado = "Si"


def formatear_consulta(consulta):
    partes = consulta.split("where")
    select = partes[0].strip()
    where = partes[1].strip()
    condiciones = where.strip("{}").split(".")

    # Eliminar elementos vacíos de las condiciones
    condiciones = [condicion.strip() for condicion in condiciones if condicion.strip()]

    # Formatear la consulta
    consulta_formateada = f"{select}\nwhere\n"
    for condicion in condiciones:
        consulta_formateada += f"    {condicion} .\n"
    consulta_formateada += "}"

    return consulta_formateada


def procesar_afirmacion(line, lista_tripletas):
    click.echo(f"SBC_P3> Añadiendo afirmacion a la base de conocimiento ... OK!")
    l = line.split(" ")
    sujeto = l[0]
    verbo = l[1]
    predicado = l[2][:-1]
    return sujeto, verbo, predicado


def load_base(line, lista_tripletas):
    ruta = line.split(" ")[1]
    click.echo(f'SBC_P3> Cargando "{ruta}" ... OK!')
    abrir_base(ruta, lista_tripletas)


def save_base(line, lista_tripletas):
    # line = '/Users/carloscole/Downloads/base_de_conocimiento_nueva.txt'
    ruta = line.split(" ")[1]
    with open(ruta, "w") as f:
        for tripleta in lista_tripletas:
            # Escribir cada tripleta en una línea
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
    print("SBC_P3> Comandos disponibles:")
    print("     print: Muestra el contenido de la base de conocimiento")
    print(
        "     add <q6:sujeto t6:verbo q6:predicado>: Añade una afirmacion a la base de conocimiento"
    )
    print("     load <ruta_base_de_conocimiento>: Carga una nueva base de conocimiento")
    print("     save <ruta_base_de_conocimiento>: Guarda la base de conocimiento")
    print(
        "     select ? where{ q6:sujeto t6:verbo q6:predicado.  }: Realiza una consulta y muestra sus resultados"
    )
    print("     draw: Guarda los resultado anteriores en formato grafo en png")
    print("     Pulsa enter para terminar con la ejecución")


def generar_grafo(resultados, tripletas_de_busqueda, nombre):
    """
    Genera y muestra un grafo donde los resultados se conectan a las entidades de las condiciones.

    :param resultados: Set con los resultados finales de la consulta.
    :param tripletas_de_busqueda: Lista de condiciones (tripletas).
    """
    click.echo(f"SBC_P3> Exportando grafo a 'grafo_resultados.png'... OK!")
    nombre = nombre.split(" ")[1]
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
    plt.savefig(f"{nombre}.png")
    plt.show()


if __name__ == "__main__":
    ejecutar()
