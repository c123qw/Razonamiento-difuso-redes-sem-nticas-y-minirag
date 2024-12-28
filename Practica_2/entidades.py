
class Regla:
    """
    Clase que define una regla que tiene 3 atributos: el consecuente, los antecedentes y el grado de verdad
    """

    def __init__(self, cons, antecedentes, gv=1.0):
        self.cons = cons
        self.antecedentes = [antecedente.strip() for antecedente in antecedentes]
        self.gv = gv


class Hecho:
    """
    Clase que define un hecho que tiene 2 atributos: el hecho y el grado de verdad
    """

    def __init__(self, hecho, gv=1.0):
        self.hecho = hecho
        self.gv = gv