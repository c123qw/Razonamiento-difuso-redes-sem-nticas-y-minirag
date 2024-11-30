from pathlib import Path
import click


class Regla:
    """
    Clase que define una regla que tiene 3 atributos el consecuente, los antecedentes y el grado de verdad
    """

    def __init__(self, cons, antecedentes, gv=1.0):
        self.cons = cons
        self.antecedentes = [antecedente.strip() for antecedente in antecedentes]
        self.gv = gv


class Hecho:
    """
    Clase que define un hecho que tiene 2 atributos elhecho y el grado de verdad
    """

    def __init__(self, hecho, gv=1.0):
        self.hecho = hecho
        self.gv = gv


@click.command()
@click.argument("ruta", type=click.Path(exists=True))
def main(ruta):
    fichero = Path(ruta)
    base_reglas = []
    base_hechos = []
    texto = fichero.read_text()
    procesar_fichero(texto, base_reglas)
    ejecutar(base_reglas, base_hechos, texto)


def ejecutar(base_reglas, base_hechos, texto):
    """
     Función que se encarga de llamar a las distintas funciones del programa que son mostrar por pantalla añadir a la
     base de hechos y para comprobar si se cumple o no se cumple la meta pedida por el ususario.
    :param base_reglas: Lista de reglas
    :param base_hechos: Lista de hechos
    :param texto: Texto
    """
    instruccion = input("> ")
    resultado = "No"
    while resultado[0:2] == "No":
        print("Pulsa enter para terminar con la ejecución")

        if len(instruccion) > 0:
            if instruccion == "print":
                mostrar(texto, base_hechos)
                instruccion = input("> ")

            elif instruccion[0:3] == "add":
                añadir_hecho(instruccion, base_hechos)
                instruccion = input("> ")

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
                    instruccion = input("> ")
            else:
                print("Instrucción no válida")
                instruccion = input("> ")
        else:
            print("La ejecucución se ha terminado")
            resultado = "Si"


def mostrar_explicabilidad(lista_explicabilidad):
    # Mostrar la ruta completa que sigue el programa
    print("Esta es la ruta completa que sigue el programa para explicar a qué reglas accede ordenadamente:")
    for elem in lista_explicabilidad:
        print(" ->", elem, end="")
    print("")
def evaluar(resultado):
    """
    Función que se encarga de clasificar el resultado en 3 categorías
    :param resultado:
    :return:
    """
    if resultado < 1 and resultado > 0.7:
        return "mucho"
    elif resultado <= 0.7 and resultado > 0.3:
        return "aceptable"
    else:
        return "poco"


def añadir_hecho(instruccion, base_hechos):
    """
    Función que se encarga de ñadir a lista de hecho un hecho introducido por el usuario compruba si no está
    en la base de hechos actual lo añade, en caso contrario, no hace nada.
    :param instruccion: Hecho introducido por el usuario
    :param base_hechos: Lista de hechos
    """
    if instruccion[-1] == "]":
        hecho, gv = instruccion.split("[")
        hecho = hecho[4:-1]
        gv = float(gv[:-1])
        if comprobar_nuevo_hecho(base_hechos, hecho):
            base_hechos.append(Hecho(hecho, gv))
        else:
            print("Este hecho ya esta en la lista")
    else:
        hecho = instruccion.split(" ")[1]
        if comprobar_nuevo_hecho(base_hechos, hecho):
            base_hechos.append(Hecho(hecho))
        else:
            print("Este hecho ya esta en la lista")


def comprobar_nuevo_hecho(base_hechos, nuevo_hecho):
    """
    Función que encarga de comprobar si el hecho introducido por el usuario no esta en la base de hechos actual
    :param base_hechos:
    :param nuevo_hecho:
    :return:
    """
    for hecho in base_hechos:
        if hecho.hecho == nuevo_hecho:
            return False
    return True


def mostrar(texto, base_hechos):
    """
    Esta función se encarga de mostrar la lista de reglas y de hechos respectivamente por pantalla
    :param texto: Texto del csv
    :param base_hechos: Lista de hechos
    """
    for line in texto.split("\n"):
        if line.startswith("#") or not line:
            continue
        print(line)

    for hecho in base_hechos:
        print(hecho.hecho, ":-", hecho.gv, "\n")


def procesar_fichero(texto, base_reglas):
    """
    Esta función se encarga de procesar el fichero primero, evita las lineas vacías y los comentarios
    después separa en consecuente y antecedentes, elimina los espacios. Dependiendo de si si la regla
    tiene grado de verdad crea un objeto Regla con su consecuente, sus antecendetes y su grado de valor, en
    caso contrario inicializa el grado de valor de la regla a 1, en ambos casos se añade la regla a la lista.

    :param texto: Texto que contiene la lista de reglas
    :param base_reglas: Lista de reglas vacia
    """
    for line in texto.split("\n"):
        if line.startswith("#") or not line:
            continue
        cons, resto = line.split(":-")
        cons = cons.strip()
        if resto[-1] == "]":
            antecedentes, gv = resto.split("[")
            antecedentes = antecedentes.split(",")
            gv = float(gv[:-1])
            base_reglas.append(Regla(cons, antecedentes, gv))
        else:
            antecedentes = resto.split(",")
            base_reglas.append(Regla(cons, antecedentes))


def backward_chain(consulta_cons, hechos, reglas, lista_explicabilidad,memo=None):
    if memo is None:
        memo = {}

    if consulta_cons in memo:
        return memo[consulta_cons]

    for hecho in hechos:
        if hecho.hecho == consulta_cons:
            lista_explicabilidad.append(hecho.hecho)
            memo[consulta_cons] = hecho.gv
            return hecho.gv

    max_gv = 0
    for regla in reglas:
        if regla.cons == consulta_cons:
            lista_explicabilidad.append(f"Regla: {regla.cons} <- {', '.join(regla.antecedentes)}")
            gv_antecedentes = 1
            for antecedente in regla.antecedentes:
                gv_antecedente = backward_chain(antecedente, hechos, reglas,lista_explicabilidad, memo)
                if gv_antecedentes == 0:
                    gv_antecedentes = 1

                gv_antecedentes = min(gv_antecedentes, gv_antecedente)
                if gv_antecedentes == 0:
                    break

            if gv_antecedentes == 0:
                gv_antecedentes = 1
            grado_actual = min(gv_antecedentes, regla.gv)
            max_gv = max(max_gv, grado_actual)

    memo[consulta_cons] = max_gv
    return max_gv


if __name__ == "__main__":
    main()
