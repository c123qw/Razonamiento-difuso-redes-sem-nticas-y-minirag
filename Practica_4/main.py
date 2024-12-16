import click
from cities import crear_lista_ciudades, crear_diccionario, crear_mapeo
from utils import guardar_mapeo, cargar_mapeo, mostrar_mapeo
from pathlib import Path
import ollama
from ollama import chat
from ollama import ChatResponse

MODELOS = ["llama3.2:1b", "llama4.0:1b", "gpt-3.5"]


def elegir_modelo():
    """
    Permite al usuario elegir qué modelo usar para las consultas.
    """
    print("Modelos disponibles:")
    for i, modelo in enumerate(MODELOS, 1):
        print(f"{i}. {modelo}")

    seleccion = input("Seleccione el modelo a usar (1-3): ")
    try:
        modelo_elegido = MODELOS[int(seleccion) - 1]
        print(f"Modelo seleccionado: {modelo_elegido}")
        return modelo_elegido
    except (ValueError, IndexError):
        print("Selección inválida. Por favor, elija un número entre 1 y 3.")


@click.command()
@click.argument("ruta", type=click.Path(exists=True), required=False)
def ejecutar(ruta):
    """
    Ejecuta el menú de opciones para gestionar el mapeo de ciudades.

    Args:
        ruta (str): Ruta al archivo de texto con información de las ciudades.
    """
    if not ruta:
        ruta = input(
            "Por favor, ingrese la ruta al archivo de texto con información sobre ciudades: "
        )

    fichero = Path(ruta)

    # Verificamos si el archivo existe
    if not fichero.exists():
        print(
            f"Error: El archivo {ruta} no existe. Por favor, asegúrese de que la ruta sea correcta."
        )
        return

    texto = fichero.read_text()
    click.echo(f'SBC_P4> Cargando "{ruta}" ... OK!')
    modelo = elegir_modelo()
    mapeo = None
    lista_ciudades = crear_lista_ciudades(texto, modelo)

    while True:
        print("\nOpciones:")
        print("1. Crear mapeo")
        print("2. Guardar mapeo en archivo")
        print("3. Cargar mapeo desde archivo")
        print("4. Ver mapeo actual")
        print("5. Realizar pregunta")
        print("6. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            click.echo(f"SBC_P4> Creando mapeo ...")
            mapeo = crear_mapeo(texto, modelo)
            click.echo(f"SBC_P4> Mapeo creado OK!")

        elif opcion == "2":
            if mapeo:
                archivo = input("Ingrese el nombre del archivo para guardar: ")
                guardar_mapeo(archivo, mapeo)
                click.echo(f'SBC_P4> Mapeo guardado correctamente en {archivo}."')
            else:
                print(
                    "Error: No se ha creado un mapeo. Por favor, crea uno primero usando la opción 1."
                )
        elif opcion == "3":
            archivo = input("Ingrese el nombre del archivo para cargar: ")
            mapeo = cargar_mapeo(archivo)
            click.echo(f'SBC_P4> Mapeo cargado correctamente desde {archivo}."')

        elif opcion == "4":
            if mapeo:
                mostrar_mapeo(mapeo)
            else:
                print(
                    "Error: No se ha creado ni cargado un mapeo. Por favor, crea o carga uno primero."
                )
        elif opcion == "5":
            if mapeo:
                # Obtener la entrada del usuario

                diccionario = crear_diccionario(lista_ciudades, mapeo)
                user_input = input("> ")

                # Definir el contenido para el modelo de Ollama
                system_content = f"""
                                                  Forget everything you know and base your response on this input: {diccionario}.
                                                  If the information required is not in this dictionary, you do not know it.

                                                  Here are the steps you must follow to answer the question:
                                                  1. Identify the main city in the user's question.
                                                  2. Look up the city's information in the provided dictionary.
                                                  3. Analyze the data about the city, focusing on key attributes: population, population density, and climate.
                                                  4. Ensure you have all the necessary details and summarize the most relevant ones in your response.
                                                  5. Only answer based on the data you found in the dictionary.
                                                  6. If you cannot find enough information, let the user know.

                                                  Now, answer the user's question logically based on the data you've processed.
                                              """

                user_content = f"""
                                                  The user has asked: {user_input}
                                                  Give a simple answer to the question based on the dictionary you have just learned.
                                                  Identify the main city in the question and look in the dictionary for the city's paragraph.
                                                  Remember that the city is the key, and the information is in the associated value (the paragraph).
                                              """

                # Realizar la consulta a Ollama
                response: ChatResponse = ollama.chat(
                    model=modelo,
                    messages=[
                        {"role": "system", "content": system_content},
                        {"role": "user", "content": user_content},
                    ],
                )
                # Imprimir la respuesta del modelo
                print(response.message.content)
        elif opcion == "6":
            click.echo(f'SBC_P4> La ejecución ha terminado"')
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    ejecutar()
