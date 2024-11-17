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
                    consulta_cons, base_hechos, base_reglas, lista_explicabilidad, 0
                )

                print(
                    "Esta es la ruta completa que sigue el progama para explicar a que reglas accede ordenadamente"
                )
                for elem in lista_explicabilidad:
                    print(" -> ", elem, end="")

                print("")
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
        hecho = instruccion.strip()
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


def backward_chain(
    consulta_cons, consulta_hechos, base_con, l_explicabilidad, indice_regla=0
):
    """
    Es una función recursiva que se encarga de implementar el algoritmo de razonamiento hacia atrás
    donde comprueba los dos casos bases, la base del algoritmo donde se realiza el calculo del grado de verdad
    donde elegimos como AND el minimo de los grados y como OR el máximo, tambié llamamos a otra funcion auxiliar que se
    encarga de copmprobar si los antecedentes se cumplen, por ultimo una lllamda recursiva que va recorriendo los elementos
    de la lista de reglas en busca de una coincidencia

    :param l_explicabilidad: lista que guarda los consecuentes y los antecedentes usados para comprobar la meta
    :param consulta_cons: hace referencia a la meta
    :param consulta_hechos: lista de hechos
    :param base_con: lista de regalas
    :param indice_regla: indice para acceder a los elementos de la lista de reglas
    :return: devuelve el grado de verdad final de la cadena
    """
    # Caso base si el consecuente pertenece a mi lista de hechos
    if len(l_explicabilidad) == 0 and consulta_cons not in l_explicabilidad:
        l_explicabilidad.append(consulta_cons)
    for hecho in consulta_hechos:
        if consulta_cons == hecho.hecho:
            return hecho.gv

    # Segundo caso base si llegaos al final de la lista de reglas, es decir, no hemos encontrado coincidencia con el consecuente
    if indice_regla >= len(base_con):
        return 0

    regla_actual = base_con[indice_regla]

    # Si encontramos una regla que tiene el consecuente que buscamos
    if regla_actual.cons == consulta_cons:
        grado_v = regla_actual.gv
        res1 = comprobar_antecedentes(
            regla_actual.antecedentes, consulta_hechos, base_con, l_explicabilidad
        )  # Verificamos si todos los antecedentes se cumplen recursivamente
        minimo = min(res1, grado_v)  # hacemos el AND con minimos

        res2 = backward_chain(
            consulta_cons, consulta_hechos, base_con, l_explicabilidad, indice_regla + 1
        )
        # Caso en el que no se encuentra el elemento pero se coge su probabilidad para comparalo con el otro elemento del OR
        if res2 > 0 and res1 == 0:
            maximo = max(res2, grado_v)  # hacemos el OR con maximos
        else:
            maximo = max(res2, minimo)  # hacemos el OR con maximos
        return maximo

    # Llamamos a la funcion de forma recusvia para pasar al siguiente eelemento de la lista de reglas
    res = backward_chain(
        consulta_cons, consulta_hechos, base_con, l_explicabilidad, indice_regla + 1
    )
    return res


def comprobar_antecedentes(
    antecedentes,
    consulta_hechos,
    base_con,
    l_explicabilidad,
    indice_antecedente=0,
):
    """
    Esta función compruba si los antecedentes se cumplen en ese caso calcula el grado de valor con un AND, en
    caso contrario, devuelve un 0

    :param l_explicabilidad: lista que guarda los consecuentes y los antecedentes usados para comprobar la meta
    :param antecedentes: los antecedentes
    :param consulta_hechos: lista de hechos
    :param base_con: lista de reglas
    :param indice_antecedente: el indice que nos permite acceder a los diferentes antecedentes
    :return: devuelve el grado de verdad

    """
    for antecedente in antecedentes:
        if antecedente not in l_explicabilidad:
            l_explicabilidad.append(antecedente)
    # Caso base si todos los antecedentes se cumplen
    if indice_antecedente >= len(antecedentes):
        return 1

    antecedente = antecedentes[indice_antecedente]
    res1 = backward_chain(antecedente, consulta_hechos, base_con, l_explicabilidad)
    if res1 > 0:
        # Si el antecedente actual se cumple pasa al siguiente antecedente
        res = comprobar_antecedentes(
            antecedentes,
            consulta_hechos,
            base_con,
            l_explicabilidad,
            indice_antecedente + 1,
        )
        minimo = min(res, res1)
        return minimo
    else:
        return 0


if __name__ == "__main__":
    main()
