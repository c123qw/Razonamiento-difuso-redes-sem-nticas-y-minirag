def backward_chain(consulta_cons, hechos, reglas, lista_explicabilidad, memo=None):
    """
    Motor de inferencia hacia atrás para determinar si se cumple una consulta.
    """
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
                gv_antecedente = backward_chain(antecedente, hechos, reglas, lista_explicabilidad, memo)
                gv_antecedentes = min(gv_antecedentes, gv_antecedente)
                if gv_antecedentes == 0:
                    break
            grado_actual = min(gv_antecedentes, regla.gv)
            max_gv = max(max_gv, grado_actual)

    memo[consulta_cons] = max_gv
    return max_gv