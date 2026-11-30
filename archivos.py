import csv
import json
import os

ENCABEZADO_CSV = ("id", "titulo", "tema", "texto")


def preparar_carpeta_datos(ruta_carpeta="datos"):
    """Crea la carpeta de datos si no existe."""
    try:
        os.makedirs(ruta_carpeta, exist_ok=True)
        return True
    except OSError as error:
        print(f"Aviso: no se pudo crear o verificar la carpeta '{ruta_carpeta}': {error}")
        return False


def cargar_criterios_json(ruta_json="datos/criterios.json"):
    """Carga criterios.json; si no existe o esta danado, avisa y retorna {}."""
    criterios = {}
    if not os.path.exists(ruta_json):
        print(f"Aviso: no se encontro '{ruta_json}'. Se usaran reglas por defecto.")
        return criterios

    archivo = None
    try:
        archivo = open(ruta_json, mode="r", encoding="utf-8")
        datos_leidos = json.load(archivo)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Aviso: '{ruta_json}' no existe o esta danado ({error}). Se continuara.")
    else:
        if type(datos_leidos) is dict:
            criterios = datos_leidos
        else:
            print(f"Aviso: '{ruta_json}' no tiene un formato de diccionario valido.")
    finally:
        if archivo is not None:
            try:
                archivo.close()
            except OSError:
                pass

    return criterios


def guardar_prompts_csv(ruta_csv, lista_prompts):
    """Guarda todos los prompts en el archivo CSV usando csv.writer y with."""
    preparar_carpeta_datos("datos")
    try:
        with open(ruta_csv, mode="w", encoding="utf-8", newline="") as archivo:
            escritor = csv.writer(archivo, delimiter=";")
            escritor.writerow(list(ENCABEZADO_CSV))
            for prompt in lista_prompts:
                fila = [
                    prompt.get("id", ""),
                    prompt.get("titulo", ""),
                    prompt.get("tema", ""),
                    prompt.get("texto", ""),
                ]
                escritor.writerow(fila)
        return True
    except OSError as error:
        print(f"Error al guardar el archivo CSV '{ruta_csv}': {error}")
        return False


def cargar_prompts_csv(ruta_csv="datos/prompts.csv"):
    """Carga prompts desde CSV; crea uno vacio si falta y avisa filas incompletas."""
    prompts = []

    if not os.path.exists(ruta_csv):
        print(f"Aviso: el archivo '{ruta_csv}' no existe. Se creara vacio.")
        guardar_prompts_csv(ruta_csv, prompts)
        return prompts

    try:
        with open(ruta_csv, mode="r", encoding="utf-8", newline="") as archivo:
            lector = csv.reader(archivo, delimiter=";")
            encabezado = next(lector, None)
            if encabezado is None:
                print(f"Aviso: el archivo '{ruta_csv}' esta vacio.")
                return prompts

            numero_fila = 1
            for fila in lector:
                numero_fila += 1

                # Omitir filas totalmente vacias
                tiene_algo = False
                for celda in fila:
                    if celda.strip() != "":
                        tiene_algo = True
                        break
                if not tiene_algo:
                    continue

                if len(fila) < 4:
                    print(f"Aviso: fila {numero_fila} incompleta en '{ruta_csv}'. Se omite.")
                    continue

                id_prompt = fila[0].strip()
                titulo = fila[1].strip()
                tema = fila[2].strip()
                # Si el texto contiene ';', se unen las partes restantes
                texto_prompt = ";".join(fila[3:]).strip()

                if id_prompt == "" or titulo == "" or tema == "" or texto_prompt == "":
                    print(f"Aviso: fila {numero_fila} tiene campos vacios en '{ruta_csv}'. Se omite.")
                    continue

                prompts.append(
                    {
                        "id": id_prompt,
                        "titulo": titulo,
                        "tema": tema,
                        "texto": texto_prompt,
                    }
                )
    except (OSError, csv.Error) as error:
        print(f"Aviso: error al leer '{ruta_csv}' ({error}). Se continuara con lo cargado.")

    return prompts


def guardar_reporte_json(ruta_reporte, reporte):
    """Guarda el diccionario del reporte en formato JSON usando with."""
    preparar_carpeta_datos("datos")
    try:
        with open(ruta_reporte, mode="w", encoding="utf-8") as archivo:
            json.dump(reporte, archivo, indent=2, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Error al guardar el reporte '{ruta_reporte}': {error}")
        return False


def agregar_historial(ruta_historial, accion):
    """Agrega una linea al final de historial.txt en modo 'a' sin borrar lo anterior."""
    preparar_carpeta_datos("datos")
    linea = f"Accion: {accion}\n"
    try:
        with open(ruta_historial, mode="a", encoding="utf-8") as archivo:
            archivo.write(linea)
        return True
    except OSError as error:
        print(f"Aviso: no se pudo registrar en '{ruta_historial}': {error}")
        return False


def leer_historial(ruta_historial="datos/historial.txt"):
    """Lee y retorna el contenido de historial.txt; si no existe, avisa."""
    if not os.path.exists(ruta_historial):
        print(f"Aviso: el archivo '{ruta_historial}' aun no existe.")
        return ""

    try:
        with open(ruta_historial, mode="r", encoding="utf-8") as archivo:
            return archivo.read()
    except OSError as error:
        print(f"Error al leer '{ruta_historial}': {error}")
        return ""