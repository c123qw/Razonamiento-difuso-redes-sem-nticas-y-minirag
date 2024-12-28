from entidades import Regla
import click
def procesar_fichero(texto, base_reglas):
    """
    Procesa el fichero, valida su formato y extrae las reglas para agregarlas a la base de reglas.
    """
    for num_linea, line in enumerate(texto.split("\n"), start=1):
        if line.startswith("#") or not line:
            continue
        try:
            if ":-" not in line:
                raise ValueError("Falta el separador ':-'.")

            cons, resto = line.split(":-")
            cons = cons.strip()
            if not cons:
                raise ValueError("El consecuente está vacío.")
            if resto[-1] == "]":
                if "[" not in resto:
                    raise ValueError("Falta el '[' para el grado de verdad.")
                antecedentes, gv = resto.split("[")
                if antecedentes == ' ':
                    raise ValueError("Los antecedentes están vacíos.")
                antecedentes = antecedentes.split(",")
                gv = float(gv[:-1].strip())
                base_reglas.append(Regla(cons, antecedentes, gv))
            else:
                partes = [ant.strip() for ant in resto.split(",") if ant.strip()]
                if " " in partes[-1]:
                    partes[-1], gv = partes[-1].split(" ")
                    click.echo(f"SBC_P2> Advertencia en la línea {num_linea}: El grado de verdad '{partes[-1]}' no está entre corchetes. "
                               f"La ejcucion continua teniendo cuenta el gv sin corchetes")
                    gv = float(gv)
                    antecedentes = partes
                    base_reglas.append(Regla(cons, antecedentes, gv))
                else:
                    if resto == ' ':
                        raise ValueError("Los antecedentes están vacíos.")
                    antecedentes = resto.split(",")
                    base_reglas.append(Regla(cons, antecedentes))
        except ValueError as ve:
            click.echo(f"SBC_P2> Error en la línea {num_linea}: {ve}")
        except Exception as e:
            click.echo(f"SBC_P2> Error inesperado en la línea {num_linea}: {e}")