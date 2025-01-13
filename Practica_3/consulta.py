import click
from tripleta import Tripleta
from funciones_complementarias import mostrar_resultados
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
    try:
        if "select" in comando:
            conseguir_objetivo(comando, select)
        elif comando.endswith("."):
            conseguir_condiciones(comando, tripletas_de_busqueda)
        elif "}" in comando:
            try:
                for objetivo in select:
                    busqueda(
                        objetivo,
                        tripletas_de_busqueda,
                        lista_tripletas,
                        resultados,
                        len(select),
                    )
                mostrar_resultados(resultados, select)
            except KeyError as ke:
                print(f"Error de clave durante la búsqueda: {ke}")
            except IndexError as ie:
                print(f"Error de índice durante la búsqueda: {ie}")
    except ValueError as ve:
        print(f"Error de valor en el procesamiento: {ve}")
    except KeyError as ke:
        print(f"Error de clave en el procesamiento: {ke}")
    except IndexError as ie:
        print(f"Error de índice en el procesamiento: {ie}")

def conseguir_objetivo(comando, select):
    """
    Extrae los objetivos de una consulta y los agrega a la lista `select`.

    :param comando: Consulta en formato string.
    :param select: Lista de objetivos a completar.
    """
    try:
        partes = comando.split("select")[1].strip()
        if "," in partes:
            try:
                for elem in partes.split(","):
                    select.append(elem.strip())
            except AttributeError as ae:
                print(f"Error al procesar los elementos de la lista: {ae}")
        else:
            select.append(partes)
        return select
    except IndexError as ie:
        print(f"Error al dividir el comando: {ie}")
    except AttributeError as ae:
        print(f"Error al trabajar con la cadena: {ae}")
    except Exception as e:
        print(f"Se produjo un error inesperado: {e}")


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


def busqueda(objetivo, condiciones, lista_tripletas, resultados, num_obj):
    """
    Realiza una búsqueda en la base de conocimiento según las condiciones dadas y
    agrega los resultados al conjunto de resultados.

    :param objetivo: El elemento que se desea buscar.
    :param condiciones: Lista de condiciones (tripletas) para la búsqueda.
    :param lista_tripletas: Lista de tripletas de la base de conocimiento.
    :param resultados: Conjunto donde se almacenan los resultados.
    """
    conjuntos_condiciones = [[] for _ in condiciones]
    l = []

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
                    print(tripleta.sujeto)
                    if num_obj == 1:
                        conjuntos_condiciones[cd].append(tripleta.sujeto)
                    else: l.append(tripleta.sujeto)
                elif pos1 == 1:
                    print(tripleta.verbo)
                    l.append(tripleta.verbo)
                    if num_obj == 1 :
                        conjuntos_condiciones[cd].append(tripleta.verbo)
                    else:
                        l.append(tripleta.sujeto)
                elif pos1 == 2:
                    print(tripleta.predicado)
                    if num_obj == 1:
                        conjuntos_condiciones[cd].append(tripleta.predicado)
                    else:
                        l.append(tripleta.predicado)

    if num_obj == 1:
        resultados_finales = conjuntos_condiciones[0]
        for conjunto in conjuntos_condiciones[1:]:
            if num_obj == 1:
                resultados_finales = [
                    r for r in resultados_finales if r in conjunto
                ]  # Intersección
    else:
        resultados_finales = l

    # Agregar los resultados finales a la lista de resultados original
    for resultado in resultados_finales:
        print(resultado)
        resultados.append(resultado)

    resultados.append('-----')


def formatear_consulta(consulta):
    """
    Formatea una consulta de tipo SPARQL-like para su procesamiento.

    :param consulta: Consulta en formato string.
    :return: Consulta formateada.
    """
    partes = consulta.split("where")
    if len(partes) != 2:
        raise ValueError("La consulta debe contener una cláusula 'where'.")

    select = partes[0].strip()
    where = partes[1].strip()

    condiciones = where.strip("{}").split(".")
    condiciones = [condicion.strip() for condicion in condiciones if condicion.strip()]

    consulta_formateada = f"{select}\nwhere\n"
    for condicion in condiciones:
        consulta_formateada += f"    {condicion} .\n"
    consulta_formateada += "}"

    return consulta_formateada
