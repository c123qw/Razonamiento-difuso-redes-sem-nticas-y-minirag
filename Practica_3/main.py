import click
from procesador_base import abrir_base, procesar_afirmacion
from tripleta import Tripleta
from script import abrir_script, procesar_script
from funciones_complementarias import mostrar_comandos, load_base, save_base, generar_grafo, mostrar_base
from consulta import procesar_consulta, formatear_consulta


@click.command()
@click.argument("rutas", nargs=-1, required=False)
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
        click.echo(f'SBC_P3> Cargando "{ruta}" ... ')
        try:
            abrir_base(ruta, lista_tripletas)
        except FileNotFoundError:
            click.echo(f"Error: No se encontró el archivo '{ruta}'.")
            return
        except IOError:
            click.echo(f"Error: No se pudo abrir el archivo '{ruta}'.")
            return

    try:
        if script:
            click.echo(f'SBC_P3> Ejecutando script "{script}" ...')
            comandos = abrir_script(script)
            procesar_script(comandos, lista_tripletas)
    except FileNotFoundError:
        click.echo(f"Error: No se encontró el archivo de script '{script}'.")
        return
    except SyntaxError:
        click.echo(f"Error: El script '{script}' contiene errores de sintaxis.")
        return

    mostrar_comandos()
    instruccion = input("SBC_P3> ")
    procesar_comando(instruccion, lista_tripletas)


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
            elif "add" in instruccion:
                line = instruccion[4:]
                click.echo(
                    f"SBC_P3> Añadiendo afirmación a la base de conocimiento ... OK!"
                )
                s, v, p = procesar_afirmacion(line, lista_tripletas)
                lista_tripletas.append(Tripleta(s, v, p))
            elif "load" in instruccion:
                load_base(instruccion, lista_tripletas)
            elif "draw" in instruccion:
                if not consulta:
                    print(
                        "SBC_P3> No se ha generado ninguna consulta por lo tanto no se puede generar el grafo"
                    )
                else:
                    generar_grafo(resultados, tripletas_de_busqueda, instruccion)
            elif "save" in instruccion:
                save_base(instruccion, lista_tripletas)
            elif "select" in instruccion:
                consulta = True
                consulta_formateada = formatear_consulta(instruccion)
                tripletas_de_busqueda = []
                select = []
                resultados = []
                print(consulta_formateada)
                for line in consulta_formateada.splitlines():
                    procesar_consulta(
                        line, select, tripletas_de_busqueda, lista_tripletas, resultados
                    )
            else:
                print("Instrucción no válida")
            mostrar_comandos()
            instruccion = input("SBC_P3> ")

        else:
            print("La ejecución se ha terminado")
            resultado = "Si"



if __name__ == "__main__":
    ejecutar()
