# Press the green button in the gutter to run the script.
import click
from pathlib import Path


class Tripleta:
    def __init__(self, sujeto, verbo, predicado):
        self.sujeto = sujeto
        self.verbo = verbo
        self.predicado = predicado
@click.command()
@click.argument("ruta", type=click.Path(exists=True))
@click.option('--script', default=None, help='Script file')
def ejecutar(ruta, script):
    click.echo(f"SBC_P3> Cargando {ruta} ... OK!")
    fichero = Path(ruta)
    texto = fichero.read_text(encoding='utf-8')
    lista_tripletas = []
    procesar(texto, lista_tripletas)
    for tripleta in lista_tripletas:
        print(tripleta.sujeto, tripleta.verbo, tripleta.predicado)

    if script:
        click.echo(f"SBC_P3> Ejecutando script {script} ... ")

def procesar(texto, lista_tripletas):
    sujeto_actual = None
    for line in texto.split("\n"):
        line = line.strip()
        if line.startswith("#") or not line:
            continue
        tipo = line[0:2]
        #print(line)
        if tipo == 'q6':
            if '"' in line:
                l = line.split(':')
                p = l[2].split('"')
                predicado = p[1]
                verbo = p[0]
            else:
                l = line.split(':')
                predicado = l[3][:-1]
                verbo = l[2].split(' ')[0]

            sujeto = l[1].split(' ')[0]
            sujeto_actual = sujeto

        elif tipo == 't6':
            if '"' in line:
                l = line.split(':')
                p = l[1].split('"')
                verbo = p[0]
                predicado = p[1]
            else:
                l = line.split(':')
                verbo = l[1].split(' ')[0]
                predicado = l[2][:-1]


        lista_tripletas.append(Tripleta(sujeto_actual,verbo,predicado))

if __name__ == "__main__":
    ejecutar()