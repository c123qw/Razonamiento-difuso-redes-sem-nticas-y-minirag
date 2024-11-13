# Press the green button in the gutter to run the script.
import click
from pathlib import Path


class Tripleta:
    def _init_(self, sujeto, verbo, predicado):
        self.sujeto = sujeto
        self.verbo = verbo
        self.predicado = predicado
@click.command()
@click.argument("ruta", type=click.Path(exists=True))
@click.option('--script', default=None, help='Script file')
def ejecutar(ruta, script):
    click.echo(f"SBC_P3> Cargando {ruta} ... OK!")
    fichero = Path(ruta)
    texto = fichero.read_text()
    lista_tripletas = []
    procesar(texto, lista_tripletas)
    for tripleta in lista_tripletas:
        print(tripleta.sujeto, tripleta.verbo, tripleta.predicado)

    if script:
        click.echo(f"SBC_P3> Ejecutando script {script} ... ")

def procesar(texto, lista_tripletas):
    for line in texto.split("\n"):
        if line.startswith("#") or not line:
            continue
        tipo = line[0:2]
        print(line)
        if tipo == 'q6':
            if '"' in line:
                l = line.split('"')
                predicado = l[1]
                predicado = predicado[:-2]
            else:
                l = line.split(':')
                predicado = l[3][:-1]

            sujeto = l[1].split(' ')[0]
            verbo = l[2].split(' ')[0]

        elif tipo == 't6':
            if '"' in line:
                l,predicado = line.split('"')
                verbo = l.split(':')[1]
            else:
                l = line.split(':')
                verbo = l[1].split(' ')
                predicado = l[2][:-1]

        lista_tripletas.append(Tripleta(sujeto,verbo,predicado))

if _name_ == '_main_':
    ejecutar()