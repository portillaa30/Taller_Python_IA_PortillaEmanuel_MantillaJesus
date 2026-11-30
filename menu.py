import archivos
import evaluador
import ordenamiento
import reportes
import validaciones


def _buscar_indice_por_id(lista_prompts, id_buscado):
    """Busca la posicion de un prompt por su id; devuelve -1 si no existe."""
    id_limpio = str(id_buscado).strip().lower()
    indice = 0
    for prompt in lista_prompts:
        id_actual = str(prompt.get("id", "")).strip().lower()
        if id_actual == id_limpio:
            return indice
        indice += 1
    return -1


def _imprimir_detalle_resultado(resultado):
    """Muestra en pantalla el resultado completo de evaluar un prompt."""
    print("\n----------------------------------------")
    print(f"ID: {resultado.get('id', '')} | Titulo: {resultado.get('titulo', '')}")
    print(f"Tema: {resultado.get('tema', '')}")
    print(f"Puntaje: {resultado.get('puntaje', 0)} / 100")
    print(f"Clasificacion: {resultado.get('clasificacion', '')}")
    print(f"Tecnica detectada: {resultado.get('tecnica', '')}")
    print(f"Penalizacion aplicada: -{resultado.get('penalizacion_total', 0)} pts")
    print(f"Alerta uso responsable: {resultado.get('alerta_responsable', False)}")

    elementos = resultado.get("elementos", {})
    print("Elementos detectados:")
    for nombre_elem, presente in elementos.items():
        estado = "Si" if presente else "No"
        print(f"  - {nombre_elem}: {estado}")

    sugerencias = resultado.get("sugerencias", [])
    if len(sugerencias) > 0:
        print("Sugerencias:")
        for sug in sugerencias:
            print(f"  * {sug}")
    print("----------------------------------------")


def _opcion_listar_paginado(lista_prompts):
    """Lista los prompts de 5 en 5 usando iter() y next()."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para mostrar.")
        return

    iterador = iter(lista_prompts)
    mostrados = 0

    while True:
        bloque = []
        for _ in range(5):
            try:
                elemento = next(iterador)
                bloque.append(elemento)
            except StopIteration:
                break

        if len(bloque) == 0:
            print("\nYa se mostraron todos los prompts.")
            break

        print("\n--- Listado de prompts ---")
        for prompt in bloque:
            mostrados += 1
            print(
                f"{mostrados}. [ID: {prompt.get('id', '')}] "
                f"{prompt.get('titulo', '')} ({prompt.get('tema', '')})"
            )
            print(f"   Texto: {prompt.get('texto', '')}")

        if mostrados >= len(lista_prompts):
            print("\nFin del listado.")
            break

        if not validaciones.confirmar_accion("¿Deseas ver los siguientes 5 prompts?"):
            break


def _opcion_buscar_prompts(lista_prompts):
    """Busca prompts por palabra clave o tema."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para buscar.")
        return

    termino = validaciones.leer_texto_no_vacio("Ingresa palabra clave o tema a buscar: ").lower()
    coincidencias = []

    for prompt in lista_prompts:
        id_p = str(prompt.get("id", "")).lower()
        titulo_p = str(prompt.get("titulo", "")).lower()
        tema_p = str(prompt.get("tema", "")).lower()
        texto_p = str(prompt.get("texto", "")).lower()

        if (
            termino in id_p
            or termino in titulo_p
            or termino in tema_p
            or termino in texto_p
        ):
            coincidencias.append(prompt)

    if len(coincidencias) == 0:
        print(f"\nNo se encontraron prompts con '{termino}'.")
        return

    print(f"\nSe encontraron {len(coincidencias)} coincidencia(s):")
    for prompt in coincidencias:
        print(
            f"- [ID: {prompt.get('id', '')}] {prompt.get('titulo', '')} "
            f"| Tema: {prompt.get('tema', '')}"
        )
        print(f"  Texto: {prompt.get('texto', '')}")


def _opcion_registrar_prompt(lista_prompts, ruta_prompts, ruta_historial):
    """Registra un nuevo prompt y lo guarda en CSV y en el historial."""
    print("\n--- Registrar nuevo prompt ---")
    nuevo_id = validaciones.leer_id_unico("ID del prompt: ", lista_prompts)
    titulo = validaciones.leer_texto_no_vacio("Titulo del prompt: ")
    tema = validaciones.leer_texto_no_vacio("Tema (ej. Python, depuracion, funciones): ")
    texto = validaciones.leer_texto_no_vacio("Texto completo del prompt: ")

    nuevo_prompt = {
        "id": nuevo_id,
        "titulo": titulo,
        "tema": tema,
        "texto": texto,
    }
    lista_prompts.append(nuevo_prompt)

    if archivos.guardar_prompts_csv(ruta_prompts, lista_prompts):
        print(f"Prompt '{nuevo_id}' registrado y guardado en CSV.")
        archivos.agregar_historial(ruta_historial, f"Registro de prompt ID={nuevo_id}")


def _opcion_editar_prompt(lista_prompts, ruta_prompts, ruta_historial):
    """Edita un prompt existente por ID y guarda en CSV y en el historial."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para editar.")
        return

    id_buscar = validaciones.leer_texto_no_vacio("Ingresa el ID del prompt a editar: ")
    indice = _buscar_indice_por_id(lista_prompts, id_buscar)

    if indice == -1:
        print(f"No existe ningun prompt con ID '{id_buscar}'.")
        return

    prompt_actual = lista_prompts[indice]
    print("\nEditando prompt (deja vacio y presiona Enter para conservar el valor actual):")
    print(f"Titulo actual: {prompt_actual.get('titulo', '')}")
    nuevo_titulo = input("Nuevo titulo: ").strip()
    if nuevo_titulo != "":
        prompt_actual["titulo"] = nuevo_titulo

    print(f"Tema actual: {prompt_actual.get('tema', '')}")
    nuevo_tema = input("Nuevo tema: ").strip()
    if nuevo_tema != "":
        prompt_actual["tema"] = nuevo_tema

    print(f"Texto actual: {prompt_actual.get('texto', '')}")
    nuevo_texto = input("Nuevo texto: ").strip()
    if nuevo_texto != "":
        prompt_actual["texto"] = nuevo_texto

    if archivos.guardar_prompts_csv(ruta_prompts, lista_prompts):
        print(f"Prompt '{prompt_actual.get('id', '')}' actualizado en CSV.")
        archivos.agregar_historial(
            ruta_historial, f"Edicion de prompt ID={prompt_actual.get('id', '')}"
        )


def _opcion_eliminar_prompt(lista_prompts, ruta_prompts, ruta_historial):
    """Elimina un prompt por ID previa confirmacion y actualiza CSV e historial."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para eliminar.")
        return

    id_buscar = validaciones.leer_texto_no_vacio("Ingresa el ID del prompt a eliminar: ")
    indice = _buscar_indice_por_id(lista_prompts, id_buscar)

    if indice == -1:
        print(f"No existe ningun prompt con ID '{id_buscar}'.")
        return

    prompt_objetivo = lista_prompts[indice]
    print(f"Prompt encontrado: [{prompt_objetivo.get('id', '')}] {prompt_objetivo.get('titulo', '')}")

    if validaciones.confirmar_accion("¿Seguro que deseas eliminar este prompt?"):
        eliminado = lista_prompts.pop(indice)
        if archivos.guardar_prompts_csv(ruta_prompts, lista_prompts):
            id_elim = eliminado.get("id", "")
            print(f"Prompt '{id_elim}' eliminado y CSV actualizado.")
            archivos.agregar_historial(ruta_historial, f"Eliminacion de prompt ID={id_elim}")
    else:
        print("Eliminacion cancelada.")


def _opcion_evaluar_uno(lista_prompts, criterios):
    """Evalua un prompt seleccionado por ID."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para evaluar.")
        return

    id_buscar = validaciones.leer_texto_no_vacio("Ingresa el ID del prompt a evaluar: ")
    indice = _buscar_indice_por_id(lista_prompts, id_buscar)

    if indice == -1:
        print(f"No existe ningun prompt con ID '{id_buscar}'.")
        return

    resultado = evaluador.evaluar_prompt(
        lista_prompts[indice],
        criterios_cfg=criterios,
        mostrar_sugerencias=True,
    )
    _imprimir_detalle_resultado(resultado)


def _opcion_evaluar_todos(lista_prompts, criterios):
    """Evalua todos los prompts cargados y muestra un resumen."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para evaluar.")
        return

    resultados = evaluador.evaluar_todos(
        lista_prompts,
        criterios_cfg=criterios,
        mostrar_sugerencias=True,
    )

    print(f"\n--- Evaluacion general ({len(resultados)} prompts) ---")
    for res in resultados:
        alerta_texto = " | ALERTA SENSIBLE" if res.get("alerta_responsable", False) else ""
        print(
            f"[ID: {res.get('id', '')}] {res.get('titulo', '')} -> "
            f"Puntaje: {res.get('puntaje', 0)} ({res.get('clasificacion', '')}) "
            f"| Tecnica: {res.get('tecnica', '')}{alerta_texto}"
        )


def _opcion_mostrar_ranking(lista_prompts, criterios):
    """Evalua los prompts, los ordena con el algoritmo propio y muestra el ranking."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts registrados para generar ranking.")
        return

    resultados = evaluador.evaluar_todos(
        lista_prompts,
        criterios_cfg=criterios,
        mostrar_sugerencias=False,
    )
    ranking = ordenamiento.ordenar_ranking(resultados)

    print("\n--- Ranking de prompts (mayor a menor puntaje) ---")
    for item in ranking:
        print(
            f"#{item.get('posicion', 0)} | Puntaje: {item.get('puntaje', 0)} "
            f"| {item.get('clasificacion', '')} | ID: {item.get('id', '')} "
            f"| {item.get('titulo', '')} | Tecnica: {item.get('tecnica', '')}"
        )


def _opcion_exportar_reporte(lista_prompts, criterios, ruta_reporte, ruta_historial):
    """Genera el reporte completo y lo exporta a datos/reporte_prompts.json."""
    if len(lista_prompts) == 0:
        print("\nNo hay prompts para exportar en el reporte.")
        return

    resultados = evaluador.evaluar_todos(
        lista_prompts,
        criterios_cfg=criterios,
        mostrar_sugerencias=True,
    )
    reporte_diccionario = reportes.generar_reporte(resultados, prompts_base=lista_prompts)

    if archivos.guardar_reporte_json(ruta_reporte, reporte_diccionario):
        print(f"\nReporte exportado correctamente en '{ruta_reporte}'.")
        archivos.agregar_historial(ruta_historial, f"Exportacion de reporte a {ruta_reporte}")


def _opcion_ver_historial(ruta_historial):
    """Muestra el contenido de datos/historial.txt."""
    print("\n--- Historial de acciones ---")
    contenido = archivos.leer_historial(ruta_historial)
    if contenido.strip() == "":
        print("(Historial vacio)")
    else:
        print(contenido)


def _mostrar_menu():
    """Imprime las 11 opciones del menu principal."""
    print("\n========================================")
    print("   EVALUADOR DE PROMPTS DE IA (CONSOLA)")
    print("========================================")
    print("1. Listar prompts (de 5 en 5)")
    print("2. Buscar prompts por palabra clave o tema")
    print("3. Registrar nuevo prompt")
    print("4. Editar prompt existente")
    print("5. Eliminar prompt")
    print("6. Evaluar un prompt por ID")
    print("7. Evaluar todos los prompts")
    print("8. Mostrar ranking de prompts")
    print("9. Exportar reporte JSON")
    print("10. Ver historial")
    print("11. Salir")
    print("========================================")


def ejecutar_menu(prompts, criterios, ruta_prompts, ruta_reporte, ruta_historial):
    """Ejecuta el ciclo principal del menu hasta elegir la opcion 11."""
    while True:
        _mostrar_menu()
        opcion = validaciones.leer_entero_en_rango("Elige una opcion (1-11): ", 1, 11)

        if opcion == 1:
            _opcion_listar_paginado(prompts)
        elif opcion == 2:
            _opcion_buscar_prompts(prompts)
        elif opcion == 3:
            _opcion_registrar_prompt(prompts, ruta_prompts, ruta_historial)
        elif opcion == 4:
            _opcion_editar_prompt(prompts, ruta_prompts, ruta_historial)
        elif opcion == 5:
            _opcion_eliminar_prompt(prompts, ruta_prompts, ruta_historial)
        elif opcion == 6:
            _opcion_evaluar_uno(prompts, criterios)
        elif opcion == 7:
            _opcion_evaluar_todos(prompts, criterios)
        elif opcion == 8:
            _opcion_mostrar_ranking(prompts, criterios)
        elif opcion == 9:
            _opcion_exportar_reporte(prompts, criterios, ruta_reporte, ruta_historial)
        elif opcion == 10:
            _opcion_ver_historial(ruta_historial)
        elif opcion == 11:
            print("\nSaliendo del programa...")
            break