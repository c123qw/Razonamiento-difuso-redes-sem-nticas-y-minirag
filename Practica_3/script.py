from pathlib import Path
from funciones_complementarias import load_base, generar_grafo
from consulta import procesar_consulta
def abrir_script(script):
    """
    Lee el archivo de comandos y retorna su contenido.
    """
    try:
        fichero = Path(script)
        if not fichero.exists():
            raise FileNotFoundError(f"El archivo o directorio '{script}' no existe.")
        comandos = fichero.read_text()
        return comandos
    except FileNotFoundError:
        raise Exception(f"El archivo de comandos '{script}' no existe.")
    except Exception as e:
        raise Exception(f"Error al leer el archivo de comandos: {e}")



def procesar_script(comandos, lista_tripletas):
    """
    Procesa el fichero comandos.txt de comandos y los ejecuta.
    """
    try:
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
    except Exception as e:
        raise Exception(f"Error al procesar los comandos: {e}")
