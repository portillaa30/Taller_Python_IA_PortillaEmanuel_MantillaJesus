def _clave_desempate_id(valor_id):
    """Convierte el id a entero si es numerico para ordenar por id menor."""
    texto_id = str(valor_id).strip()
    try:
        numero_id = int(texto_id)
    except ValueError:
        return (1, texto_id.lower())
    else:
        return (0, numero_id)


def _debe_ir_antes(elemento_a, elemento_b):
    """Devuelve True si elemento_a debe ir antes que elemento_b."""
    puntaje_a = elemento_a.get("puntaje", 0)
    puntaje_b = elemento_b.get("puntaje", 0)

    if puntaje_a > puntaje_b:
        return True
    if puntaje_a < puntaje_b:
        return False

    # Empate en puntaje: va primero el id menor
    clave_a = _clave_desempate_id(elemento_a.get("id", ""))
    clave_b = _clave_desempate_id(elemento_b.get("id", ""))
    return clave_a < clave_b


def ordenar_ranking(resultados_evaluacion):
    """Ordena los prompts de mayor a menor puntaje con algoritmo propio de insercion."""
    lista_ordenada = []

    for item in resultados_evaluacion:
        copia_item = {}
        for clave, valor in item.items():
            copia_item[clave] = valor
        lista_ordenada.append(copia_item)

    cantidad = len(lista_ordenada)
    for indice in range(1, cantidad):
        actual = lista_ordenada[indice]
        posicion = indice - 1

        while posicion >= 0 and _debe_ir_antes(actual, lista_ordenada[posicion]):
            lista_ordenada[posicion + 1] = lista_ordenada[posicion]
            posicion -= 1

        lista_ordenada[posicion + 1] = actual

    posicion_ranking = 1
    for elemento in lista_ordenada:
        elemento["posicion"] = posicion_ranking
        posicion_ranking += 1

    return lista_ordenada