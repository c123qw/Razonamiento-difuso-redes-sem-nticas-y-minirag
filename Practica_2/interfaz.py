import click
from pathlib import Path
from procesador import procesar_fichero
from hechos import añadir_hecho
from motor_inferencia import backward_chain

def mostrar_comandos():
    """
    Muestra los comandos disponibles al usuario.
    """
    print("SBC_P2> Comandos disponibles:")
    print("     print: Muestra el contenido de la base de conocimiento")
    print("     add < hecho [gv]>: Añade un hecho a la base de conocimiento, el gv es opcional, por defecto es 1")
    print("     <pregunta?>: Para realizar la consulta")
    print("     Pulsa enter para terminar con la ejecución")

def mostrar_explicabilidad(lista_explicabilidad):
    """
    Muestra la ruta completa seguida por el programa para la explicabilidad.
    """
    print("Esta es la ruta completa que sigue el programa para explicar a qué reglas accede ordenadamente:")
    for elem in lista_explicabilidad:
        print(" ->", elem, end="")
    print("")

def ejecutar(base_reglas, base_hechos, texto):
    """
    Ejecuta el programa interactivo con los comandos proporcionados.
    """
    mostrar_comandos()
    instruccion = input("> ")
    resultado = "No"
    while resultado[0:2] == "No":
        if len(instruccion) > 0:
            if instruccion == "print":
                mostrar(texto, base_hechos)

            elif instruccion[0:3] == "add":
                añadir_hecho(instruccion, base_hechos)

            elif instruccion[-1] == "?":
                consulta_cons = instruccion[:-1]
                lista_explicabilidad = []
                res = backward_chain(
                    consulta_cons, base_hechos, base_reglas, lista_explicabilidad, memo=None
                )

                mostrar_explicabilidad(lista_explicabilidad)

                if res == 1:
                    resultado = "Sí"
                    print(resultado)
                elif res > 0:
                    resultado = "Sí"
                    cantidad = evaluar(res)
                    print(resultado + ",", cantidad, "(" + str(res) + ")")
                else:
                    resultado = "No"
                    print(resultado)
            else:
                print("Instrucción no válida")

            mostrar_comandos()
            instruccion = input("> ")

        else:
            print("La ejecución se ha terminado")
            resultado = "Sí"

def evaluar(resultado):
    """
    Clasifica el resultado en tres categorías: mucho, aceptable o poco.
    """
    if resultado < 1 and resultado > 0.7:
        return "mucho"
    elif resultado <= 0.7 and resultado > 0.3:
        return "aceptable"
    else:
        return "poco"

def mostrar(texto, base_hechos):
    """
    Muestra la lista de reglas y hechos por pantalla.
    """
    for line in texto.split("\n"):
        if line.startswith("#") or not line:
            continue
        print(line)

    for hecho in base_hechos:
        print(hecho.hecho, "[" + str(hecho.gv) + "]")
