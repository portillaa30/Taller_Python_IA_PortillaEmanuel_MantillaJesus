from ordenamiento import ordenar_ranking


def _buscar_titulo_por_id(id_buscado, prompts_originales):
    """Busca el titulo de un prompt por su id usando un ciclo sencillo."""
    for prompt in prompts_originales:
        if str(prompt.get("id", "")) == str(id_buscado):
            return prompt.get("titulo", "")
    return ""


def _obtener_mejor_y_peor(ranking_ordenado):
    """Calcula mejor y peor prompt recorriendo el ranking sin usar max() ni min()."""
    if not ranking_ordenado:
        return {"id": None, "puntaje": 0}, {"id": None, "puntaje": 0}

    # Como el ranking ya viene ordenado de mayor a menor puntaje (y menor id en empate),
    # el primero es el mejor y el ultimo es el peor.
    mejor = ranking_ordenado[0]
    peor = ranking_ordenado[0]

    for item in ranking_ordenado:
        if item.get("puntaje", 0) > mejor.get("puntaje", 0):
            mejor = item
        if item.get("puntaje", 0) < peor.get("puntaje", 0):
            peor = item

    return (
        {"id": mejor.get("id"), "puntaje": mejor.get("puntaje", 0)},
        {"id": peor.get("id"), "puntaje": peor.get("puntaje", 0)},
    )


def construir_reporte(resultados_evaluacion, prompts_originales=None):
    """Genera el diccionario completo para datos/reporte_prompts.json."""
    if prompts_originales is None:
        prompts_originales = []

    ranking_ordenado = ordenar_ranking(resultados_evaluacion)
    total_prompts = len(ranking_ordenado)

    suma_puntajes = 0
    conteo_clasificacion = {
        "Deficiente": 0,
        "Regular": 0,
        "Bueno": 0,
        "Excelente": 0,
    }
    conteo_tecnica = {
        "zero-shot": 0,
        "few-shot": 0,
        "chain-of-thought": 0,
    }
    alertas_id = []
    ranking_formateado = []
    sugerencias_generales = []

    for item in ranking_ordenado:
        puntaje = item.get("puntaje", 0)
        clasificacion = item.get("clasificacion", "Deficiente")
        tecnica = item.get("tecnica", "zero-shot")
        prompt_id = item.get("id", "")

        suma_puntajes += puntaje

        if clasificacion in conteo_clasificacion:
            conteo_clasificacion[clasificacion] += 1

        if tecnica in conteo_tecnica:
            conteo_tecnica[tecnica] += 1

        if item.get("alerta_responsable", False):
            alertas_id.append(prompt_id)

        titulo = item.get("titulo", "")
        if not titulo:
            titulo = _buscar_titulo_por_id(prompt_id, prompts_originales)

        ranking_formateado.append(
            {
                "posicion": item.get("posicion", 0),
                "id": prompt_id,
                "titulo": titulo,
                "puntaje": puntaje,
                "clasificacion": clasificacion,
                "tecnica": tecnica,
                "elementos": dict(item.get("elementos", {})),
            }
        )

        for sugerencia in item.get("sugerencias", []):
            if sugerencia not in sugerencias_generales:
                sugerencias_generales.append(sugerencia)

    if total_prompts > 0:
        promedio = round(suma_puntajes / total_prompts, 2)
    else:
        promedio = 0.0

    mejor_prompt, peor_prompt = _obtener_mejor_y_peor(ranking_ordenado)

    return {
        "resumen": {
            "total_prompts": total_prompts,
            "promedio_puntaje": promedio,
            "mejor_prompt": mejor_prompt,
            "peor_prompt": peor_prompt,
            "por_clasificacion": conteo_clasificacion,
        },
        "por_tecnica": conteo_tecnica,
        "alertas_uso_responsable": alertas_id,
        "ranking": ranking_formateado,
        "sugerencias": sugerencias_generales,
    }