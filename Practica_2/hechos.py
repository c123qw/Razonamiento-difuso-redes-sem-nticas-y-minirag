from entidades import Hecho
import click
def añadir_hecho(instruccion, base_hechos):
    """
    Añade un hecho a la base de hechos si no está presente y valida su formato.
    """
    try:
        if instruccion[-1] == "]":
            if "[" not in instruccion:
                raise ValueError("Falta el '[' para el grado de verdad.")
            hecho, gv = instruccion.split("[")
            hecho = hecho[4:-1].strip()
            gv = gv[:-1].strip()
            if not gv.replace('.', '', 1).isdigit():
                raise ValueError(f"El grado de verdad '{gv}' no es válido. Debe ser un número.")
            gv = float(gv)
            if comprobar_nuevo_hecho(base_hechos, hecho):
                base_hechos.append(Hecho(hecho, gv))
            else:
                click.echo("SBC_P2> Este hecho ya está en la lista.")
        else:
            hecho = instruccion.split(" ")[1]
            if comprobar_nuevo_hecho(base_hechos, hecho):
                base_hechos.append(Hecho(hecho))
            else:
                click.echo("SBC_P2> Este hecho ya está en la lista.")
    except ValueError as ve:
        click.echo(f"SBC_P2> Error al añadir hecho: {ve}")
    except Exception as e:
        click.echo(f"SBC_P2> Error inesperado al añadir hecho: {e}")

def comprobar_nuevo_hecho(base_hechos, nuevo_hecho):
    """
    Comprueba si el hecho introducido ya está en la base de hechos.
    """
    for hecho in base_hechos:
        if hecho.hecho == nuevo_hecho:
            return False
    return True