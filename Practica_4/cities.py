import ollama


def crear_lista_ciudades(texto, modelo):
    prompt = f"""
    Given the following information about several cities:
    {texto}

    Please generate a list with the main city mentioned in each paragraph. Each item in the list should correspond to the city mentioned in that paragraph.
    The length of the list has to be the same as the number of paragraphs.
    Do not return anything else, only the list.
    Example:
    ['Madrid', 'Barcelona', 'Tokyo', 'London', 'Los Angeles', 'Cairo']
    """

    # Consultar a Ollama para generar la lista de ciudades
    response = ollama.chat(
        model=modelo,
        messages=[
            {
                "role": "system",
                "content": "Generate a list with the main city mentioned in each paragraph.",
            },
            {"role": "user", "content": prompt},
        ],
    )

    # Extraer el contenido de la respuesta
    city_list_response = response.message.content
    # Intentar convertir la respuesta en una lista de Python
    try:
        city_list = eval(city_list_response)
        return city_list
    except Exception as e:
        print("Error al procesar la respuesta:", e)
        return city_list_response


def crear_diccionario(lista, texto):
    dicc = {}
    parrafos = texto.split("\n")
    i = 0
    for l in lista:
        dicc[l] = parrafos[i]
        i += 2
    return dicc


def crear_mapeo(texto, modelo):
    """
    Analiza un texto con información sobre ciudades y reescribe cada párrafo
    incluyendo sólo los atributos clave más importantes.

    Args:
        texto (str): Texto con párrafos de información sobre diferentes ciudades.

    Returns:
        str: Texto reescrito con los atributos clave seleccionados.
    """
    prompt = f"""
    Summarize each paragraph and assure to include population, population density and climate, in natural language.
    Here is the text:
    {texto}

    Return the rewritten text, keeping the paragraph structure intact, without including introductory or concluding lines. Just focus on summarizing the key details of each paragraph.
    """

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "system",
                "content": "Summarize paragraphs about cities while keeping the structure.",
            },
            {"role": "user", "content": prompt},
        ],
    )

    return response.message.content
