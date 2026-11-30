RANGOS_CLASIFICACION = (
    ("Deficiente", 0, 39),
    ("Regular", 40, 69),
    ("Bueno", 70, 89),
    ("Excelente", 90, 100),
)

PESOS_BASE = {
    "instruccion": 25,
    "contexto": 15,
    "datos_entrada": 15,
    "indicador_salida": 15,
    "claridad": 15,
    "especificidad": 15,
}

# Unica variable global justificada del programa: contador de evaluaciones en la sesion
evaluaciones_realizadas = 0


def _contiene_alguna_palabra(texto_minuscula, conjunto_palabras):
    """Devuelve True si alguna palabra o frase del conjunto aparece en el texto."""
    for palabra in conjunto_palabras:
        if palabra != "" and palabra.lower() in texto_minuscula:
            return True
    return False


def _contar_palabras(texto):
    """Cuenta las palabras de un texto separadas por espacios."""
    partes = texto.split()
    return len(partes)


def _limitar_rango_puntaje(puntaje):
    """Mantiene el puntaje final entre 0 y 100 sin usar min() ni max()."""
    if puntaje < 0:
        return 0
    if puntaje > 100:
        return 100
    return puntaje


def clasificar_puntaje(puntaje, rangos=RANGOS_CLASIFICACION):
    """Clasifica el puntaje segun la tupla de rangos."""
    for nombre_rango, minimo, maximo in rangos:
        if puntaje >= minimo and puntaje <= maximo:
            return nombre_rango
    return "Deficiente"


def detectar_tecnica(texto_minuscula, cfg_tecnicas):
    """Detecta si el prompt es few-shot, chain-of-thought o zero-shot."""
    few_shot_claves = set(
        cfg_tecnicas.get("few-shot", ("ejemplo 1", "por ejemplo", "caso 1", "muestra"))
    )
    cot_claves = set(
        cfg_tecnicas.get(
            "chain-of-thought",
            ("paso a paso", "razonamiento", "analiza antes", "explica como llegaste", "explica cómo llegaste"),
        )
    )

    if _contiene_alguna_palabra(texto_minuscula, few_shot_claves):
        return "few-shot"
    if _contiene_alguna_palabra(texto_minuscula, cot_claves):
        return "chain-of-thought"
    return "zero-shot"


def ajustar_pesos(*diccionarios_extra, **pesos_directos):
    """Ajusta los pesos de los criterios usando *args y **kwargs."""
    pesos_finales = {}
    for criterio in PESOS_BASE:
        pesos_finales[criterio] = PESOS_BASE[criterio]

    for extra in diccionarios_extra:
        if type(extra) is dict:
            for criterio, valor in extra.items():
                if criterio in pesos_finales and type(valor) is int:
                    pesos_finales[criterio] = valor

    for criterio, valor in pesos_directos.items():
        if criterio in pesos_finales and type(valor) is int:
            pesos_finales[criterio] = valor

    return pesos_finales


def evaluar_prompt(prompt_dict, criterios_cfg=None, mostrar_sugerencias=True):
    """Evalua un prompt de 0 a 100 y retorna su resultado detallado."""
    global evaluaciones_realizadas

    if type(criterios_cfg) is dict:
        config = criterios_cfg
    else:
        config = {}

    criterios_json = config.get("criterios", {})
    penalizaciones_json = config.get("penalizaciones", {})
    tecnicas_json = config.get("tecnicas", {})
    responsable_json = config.get("uso_responsable", {})
    pesos = ajustar_pesos(config.get("pesos", {}))

    texto = str(prompt_dict.get("texto", ""))
    texto_minuscula = texto.lower()
    cantidad_palabras = _contar_palabras(texto)

    claves_instruccion = set(
        criterios_json.get("instruccion", {}).get(
            "palabras_clave",
            ("explica", "escribe", "genera", "clasifica", "revisa", "resume", "corrige", "crea", "analiza", "compara"),
        )
    )
    claves_contexto = set(
        criterios_json.get("contexto", {}).get(
            "palabras_clave",
            ("actua como", "actúa como", "eres", "imagina", "para", "porque", "situacion", "situación", "en el contexto de", "como mentor"),
        )
    )
    claves_entrada = set(
        criterios_json.get("datos_entrada", {}).get(
            "palabras_clave",
            ("```", '"', "'", "entrada:", "codigo:", "código:", "datos:", "ejemplo:", "texto:"),
        )
    )
    claves_salida = set(
        criterios_json.get("indicador_salida", {}).get(
            "palabras_clave",
            ("tabla", "json", "lista", "maximo", "máximo", "minimo", "mínimo", "formato", "pasos", "puntos", "lineas", "líneas"),
        )
    )
    claves_especificidad = set(
        criterios_json.get("especificidad", {}).get(
            "palabras_clave",
            ("sin usar", "evitando", "incluye", "solo", "python", "enfoque", "restriccion", "restricción", "exactamente", "version", "versión"),
        )
    )

    cfg_claridad = criterios_json.get("claridad", {})
    max_palabras_claridad = cfg_claridad.get("max_palabras", 120)
    conectores_saturacion = set(
        cfg_claridad.get(
            "conectores_saturacion",
            ("y ademas", "y además", "por otro lado", "ademas de eso", "además de eso"),
        )
    )

    puntaje = 0
    sugerencias = []

    # 1. Instruccion
    tiene_instruccion = _contiene_alguna_palabra(texto_minuscula, claves_instruccion)
    if tiene_instruccion:
        puntaje += pesos["instruccion"]
    elif mostrar_sugerencias:
        sugerencias.append(
            criterios_json.get("instruccion", {}).get(
                "sugerencia",
                "Incluye un verbo de accion claro para indicar que debe hacer el modelo.",
            )
        )

    # 2. Contexto
    tiene_contexto = _contiene_alguna_palabra(texto_minuscula, claves_contexto)
    if tiene_contexto:
        puntaje += pesos["contexto"]
    elif mostrar_sugerencias:
        sugerencias.append(
            criterios_json.get("contexto", {}).get(
                "sugerencia",
                "Agrega contexto, rol, situacion o proposito para orientar la respuesta.",
            )
        )

    # 3. Datos de entrada
    tiene_entrada = _contiene_alguna_palabra(texto_minuscula, claves_entrada)
    if tiene_entrada:
        puntaje += pesos["datos_entrada"]
    elif mostrar_sugerencias:
        sugerencias.append(
            criterios_json.get("datos_entrada", {}).get(
                "sugerencia",
                "Incluye delimitadores o datos concretos con los que trabaje el modelo.",
            )
        )

    # 4. Indicador de salida
    tiene_salida = _contiene_alguna_palabra(texto_minuscula, claves_salida)
    if tiene_salida:
        puntaje += pesos["indicador_salida"]
    elif mostrar_sugerencias:
        sugerencias.append(
            criterios_json.get("indicador_salida", {}).get(
                "sugerencia",
                "Indica el formato o limite esperado en la respuesta.",
            )
        )

    # 5. Claridad y division en tareas simples (sin exigir "paso 1" ni listas explicitas)
    sin_saturacion = not _contiene_alguna_palabra(texto_minuscula, conectores_saturacion)
    tiene_claridad = (
        cantidad_palabras >= 5
        and cantidad_palabras <= max_palabras_claridad
        and sin_saturacion
    )
    if tiene_claridad:
        puntaje += pesos["claridad"]
    elif mostrar_sugerencias:
        sugerencias.append(
            cfg_claridad.get(
                "sugerencia",
                "Redacta con claridad y enfoca en una tarea principal sin saturar ni mezclar muchas peticiones.",
            )
        )

    # 6. Especificidad
    tiene_especificidad = _contiene_alguna_palabra(texto_minuscula, claves_especificidad)
    if tiene_especificidad:
        puntaje += pesos["especificidad"]
    elif mostrar_sugerencias:
        sugerencias.append(
            criterios_json.get("especificidad", {}).get(
                "sugerencia",
                "Agrega detalles o restricciones concretas para reducir la ambiguedad.",
            )
        )

    # 7. Tecnica
    tecnica = detectar_tecnica(texto_minuscula, tecnicas_json)

    # 8. Penalizaciones
    min_palabras = penalizaciones_json.get("min_palabras", 6)
    penalizacion_corto = penalizaciones_json.get("penalizacion_corto", 15)
    puntos_por_ambigua = penalizaciones_json.get("puntos_por_ambigua", 5)
    max_penalizacion_ambigua = penalizaciones_json.get("max_penalizacion_ambigua", 15)
    palabras_ambiguas = set(
        penalizaciones_json.get(
            "palabras_ambiguas",
            ("algo", "cosas", "etc", "como quieras", "bien hecho", "lo que sea"),
        )
    )

    penalizacion_total = 0
    if cantidad_palabras < min_palabras:
        puntaje -= penalizacion_corto
        penalizacion_total += penalizacion_corto
        if mostrar_sugerencias:
            sugerencias.append(
                penalizaciones_json.get(
                    "sugerencia_corto",
                    "El prompt es muy corto; amplialo con mas informacion util.",
                )
            )

    cantidad_ambiguas = 0
    for palabra_ambigua in palabras_ambiguas:
        if palabra_ambigua != "" and palabra_ambigua.lower() in texto_minuscula:
            cantidad_ambiguas += 1

    if cantidad_ambiguas > 0:
        descuento_ambiguo = cantidad_ambiguas * puntos_por_ambigua
        if descuento_ambiguo > max_penalizacion_ambigua:
            descuento_ambiguo = max_penalizacion_ambigua
        puntaje -= descuento_ambiguo
        penalizacion_total += descuento_ambiguo
        if mostrar_sugerencias:
            sugerencias.append(
                penalizaciones_json.get(
                    "sugerencia_ambigua",
                    "Evita palabras ambiguas como 'algo', 'cosas' o 'etc.' y se mas concreto.",
                )
            )

    puntaje = _limitar_rango_puntaje(puntaje)
    clasificacion = clasificar_puntaje(puntaje)

    # 9. Alerta de uso responsable
    claves_sensibles = set(
        responsable_json.get(
            "palabras_sensibles",
            ("contraseña", "contrasena", "clave", "tarjeta", "cvv", "cedula", "cédula", "correo personal", "telefono", "teléfono", "token", "api_key"),
        )
    )
    alerta_responsable = _contiene_alguna_palabra(texto_minuscula, claves_sensibles)
    if alerta_responsable and mostrar_sugerencias:
        sugerencias.append(
            responsable_json.get(
                "sugerencia",
                "Alerta de uso responsable: no incluyas datos sensibles ni personales.",
            )
        )

    evaluaciones_realizadas += 1

    elementos = {
        "instruccion": tiene_instruccion,
        "contexto": tiene_contexto,
        "datos_entrada": tiene_entrada,
        "indicador_salida": tiene_salida,
        "claridad": tiene_claridad,
        "especificidad": tiene_especificidad,
    }

    return {
        "id": prompt_dict.get("id", ""),
        "titulo": prompt_dict.get("titulo", ""),
        "tema": prompt_dict.get("tema", ""),
        "puntaje": puntaje,
        "clasificacion": clasificacion,
        "tecnica": tecnica,
        "penalizacion_total": penalizacion_total,
        "alerta_responsable": alerta_responsable,
        "elementos": elementos,
        "sugerencias": sugerencias,
    }


def evaluar_todos(lista_prompts, criterios_cfg=None, mostrar_sugerencias=True):
    """Evalua una lista de prompts y devuelve la lista de resultados."""
    resultados = []
    for prompt in lista_prompts:
        resultado = evaluar_prompt(
            prompt,
            criterios_cfg=criterios_cfg,
            mostrar_sugerencias=mostrar_sugerencias,
        )
        resultados.append(resultado)
    return resultados