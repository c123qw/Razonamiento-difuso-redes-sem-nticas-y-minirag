from pathlib import Path


class Regla:
    def __init__(self, cons, antecedentes, gv=1):
        self.cons = cons
        self.antecedentes = [antecedente.strip() for antecedente in antecedentes]
        self.gv = gv

class Hecho:
    def __init__(self, hecho, gv):
        self.hecho = hecho
        self.gv = gv


def main():
    fichero = leer_fichero()

    base_reglas = []
    base_hechos = set()
    texto = fichero.read_text()
    procesar_fichero(texto, base_reglas)
    instruccion = input()
    while instruccion[-1] != '?':
        if instruccion == 'print':
            mostrar(texto, base_hechos)
        elif instruccion[0:3] == 'add':
            hecho, gv = instruccion.split("[")
            hecho = hecho[4:]
            gv = gv[:-1]        
            base_hechos.add(Hecho(hecho,gv))
            
        instruccion = input() 
    
    consulta_cons  = instruccion[:-1]

    if backward_chain(consulta_cons, base_hechos, base_reglas, 0):
        print('SI')
    else:
        print('NO')

def mostrar(base_reglas, base_hechos):
    for line in base_reglas.split("\n"):
        if line.startswith('#') or not line:
            continue
        print(line)
        
    for hecho in base_hechos:
        print(hecho.hecho, " ", hecho.gv ,'\n')

def procesar_fichero(texto, base_reglas):
    for line in texto.split("\n"):
        if line.startswith('#') or not line:
            continue
        cons, resto = line.split(":-")
        cons = cons.strip()
        if resto[-1] == ']':
            antecedentes, gv = resto.split("[")
            antecedentes = antecedentes.split(',')
            gv = gv[:-1]
            base_reglas.append(Regla(cons, antecedentes, gv))
        else:
            antecedentes = resto.split(',')
            base_reglas.append(Regla(cons, antecedentes))


def backward_chain(consulta_cons, consulta_hechos, base_reglas, i=0):
    # Caso base: si la consulta ya está en los hechos conocidos
    print(consulta_cons)
    for elemento in consulta_hechos:
        print(elemento.hecho)
    if consulta_cons in consulta_hechos:
        return True

    # Caso base: si hemos llegado al final de la base de conocimiento sin encontrar una regla adecuada
    if i >= len(base_reglas):
        return False

    regla_actual = base_reglas[i]
    
    # Si encontramos una regla que tiene la conclusión que buscamos
    if regla_actual.cons == consulta_cons:
        # Verificamos si todos los antecedentes se cumplen recursivamente
        if comprobar_antecedentes(regla_actual.antecedentes, consulta_hechos, base_reglas):
            return True

    # Si la regla actual no es suficiente, pasar a la siguiente regla
    return backward_chain(consulta_cons, consulta_hechos, base_reglas, i + 1)

# Verificación de antecedentes de manera recursiva


def comprobar_antecedentes(antecedentes, consulta_hechos, base_reglas, i=0):
    # Caso base: si hemos verificado todos los antecedentes
    if i >= len(antecedentes):
        return True

    # Verificar si el antecedente actual se puede probar recursivamente
    antecedente = antecedentes[i]
    if backward_chain(antecedente, consulta_hechos, base_reglas):
        # Si el antecedente actual se cumple, pasar al siguiente antecedente
        return comprobar_antecedentes(antecedentes, consulta_hechos, base_reglas, i + 1)
    else:
        # Si un antecedente no se cumple, la regla falla
        return False


def leer_fichero():
    
    ruta = input('Introduce al ruta de tu fichero')
    fichero = Path(ruta)
    return fichero


if __name__ == "__main__":
    main()
