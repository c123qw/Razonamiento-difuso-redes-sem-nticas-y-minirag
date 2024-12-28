from pathlib import Path
import click
from interfaz import ejecutar
from procesador import procesar_fichero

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
    if not fichero.exists():
        click.echo(f"SBC_P2> Error: El archivo {ruta} no existe.")
        return
    base_reglas = []
    base_hechos = []
    try:
        texto = fichero.read_text()
        procesar_fichero(texto, base_reglas)
        click.echo("SBC_P2> Base de reglas procesada correctamente.")
    except Exception as e:
        click.echo(f"SBC_P2> Se produjo un error al procesar el archivo: {e}")
        return
    ejecutar(base_reglas, base_hechos, texto)



if __name__ == "__main__":
    main()
