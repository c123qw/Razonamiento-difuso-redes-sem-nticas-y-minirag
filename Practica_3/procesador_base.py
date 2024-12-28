from pathlib import Path
from tripleta import Tripleta
import click

def abrir_base(ruta, lista_tripletas):
    """
    Carga el contenido de una base de conocimiento y la procesa.
    """
    try:
        fichero = Path(ruta)
        if not fichero.exists():
            raise FileNotFoundError(f"El archivo o directorio '{ruta}' no existe.")
        texto = fichero.read_text()
        procesar_base(texto, lista_tripletas)
    except FileNotFoundError:
        raise Exception(f"El archivo de base de conocimiento '{ruta}' no existe.")
    except Exception as e:
        raise Exception(f"Error al abrir la base de conocimiento '{ruta}': {e}")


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


def procesar_afirmacion(line, lista_tripletas):
    """
    Procesa una afirmación y la agrega como tripleta a la base de conocimiento.

    :param line: Línea con la afirmación en formato string.
    :param lista_tripletas: Lista donde se agrega la tripleta.
    :return: Sujeto, verbo y predicado de la afirmación.
    """
    try:
        l = line.split(" ")
        if len(l) < 3:
            raise ValueError("La afirmación debe tener un formato válido: sujeto verbo predicado.")
        sujeto = l[0]
        verbo = l[1]
        predicado = l[2][:-1]
        return sujeto, verbo, predicado
    except Exception as e:
        click.echo(f"Error al procesar la afirmación: {e}")
        return None, None, None