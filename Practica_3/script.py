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
            raise FileNotFoundError(f"El archivo de comandos '{script}' no existe.")
        # Leer contenido con codificación explícita para evitar problemas con caracteres especiales
        comandos = fichero.read_text(encoding='utf-8')
        return comandos
    except FileNotFoundError as e:
        raise FileNotFoundError(f"No se encontró el archivo: {script}.") from e
    except UnicodeDecodeError as e:
        raise IOError(f"Error al decodificar el archivo '{script}'. Verifica la codificación.") from e
    except IOError as e:
        raise IOError(f"Error al leer el archivo '{script}'.") from e


def procesar_script(comandos, lista_tripletas):
    """
    Procesa el fichero comandos.txt de comandos y los ejecuta.
    """

    tripletas_de_busqueda = []
    select = []
    resultados = []

    for comando in comandos.splitlines():
        comando = comando.strip()
        if not comando:
            continue  # Ignorar líneas vacías

        if comando.startswith("load"):
            load_base(comando, lista_tripletas)
        elif comando.startswith("draw"):
            generar_grafo(resultados, tripletas_de_busqueda, comando)
        procesar_consulta(
            comando, select, tripletas_de_busqueda, lista_tripletas, resultados
        ) # Procesar consulta