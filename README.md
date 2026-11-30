# Taller_Python_IA_PortillaEmanuel_MantillaJesus
Proyecto de nivelacion en python: "PromptCheck" por Jesus Dario Urrea Mantilla y Emanuel Santiago Portilla Duque:
# Evaluador de Prompts de IA en Python

Aplicación de consola en Python para gestionar, evaluar, ordenar por ranking y generar reportes estadísticos sobre prompts de inteligencia artificial orientados a programación.

- **Repositorio:** `Taller_Python_IA_PortillaEmanuel_MantillaJesus`
- **Integrantes:** Emanuel Portilla y Jesús Mantilla

---

## Estructura del repositorio

```text
Taller_Python_IA_PortillaEmanuel_MantillaJesus/
├── diseno/
│   └── evaluar_prompt.psc
├── datos/
│   ├── criterios.json
│   ├── prompts.csv
│   ├── reporte_prompts.json
│   └── historial.txt
├── validaciones.py
├── archivos.py
├── evaluador.py
├── ordenamiento.py
├── reportes.py
├── menu.py
├── main.py
├── bitacora_ia.md
└── README.md
```

---

## Módulos principales

- **`main.py`:** prepara la carpeta de datos, registra el inicio y cierre en el historial, carga criterios y prompts, y ejecuta el menú principal dentro de bloques `try / except / finally`.
- **`menu.py`:** implementa el menú interactivo de 11 opciones (listado paginado de 5 en 5 con `iter()` y `next()`, búsqueda, alta, edición, eliminación, evaluación individual, evaluación general, ranking, exportación de reporte JSON, visualización de historial y salida).
- **`evaluador.py`:** evalúa prompts de 0 a 100 según instrucción, contexto, datos de entrada, indicador de salida, claridad/simplicidad, especificidad, técnica (*zero-shot*, *few-shot*, *chain-of-thought*), penalizaciones y alerta de uso responsable, leyendo configuración desde `datos/criterios.json`.
- **`ordenamiento.py`:** ordena los prompts de mayor a menor puntaje y desempata por menor `id` mediante un algoritmo propio de inserción (sin `sort()` ni `sorted()`).
- **`reportes.py`:** calcula estadísticas generales, conteos por clasificación y técnica, alertas de uso responsable, ranking y sugerencias sin usar `max()` ni `min()`, para exportar a `datos/reporte_prompts.json`.
- **`archivos.py`:** gestiona lectura y escritura de `prompts.csv` (`;`), `criterios.json`, `reporte_prompts.json` y `historial.txt` en modo `'a'`, controlando archivos faltantes, JSON corrupto y filas CSV incompletas.
- **`validaciones.py`:** valida números enteros en rango, textos no vacíos, IDs únicos y confirmaciones `s/n`.

---

## Cómo ejecutar el programa

1. Clona o descarga el repositorio y abre una terminal en la carpeta raíz del proyecto:
   ```bash
   cd Taller_Python_IA_PortillaEmanuel_MantillaJesus
   ```
2. Asegúrate de tener **Python 3** instalado en tu equipo.
3. Ejecuta el punto de entrada:
   ```bash
   python main.py
   ```
## Opción 2: Ejecucion mediante Visual Studio Code:
1. Selecciona la carpeta con el proyecto desde "abrir carpeta"
2. Busca y ejecuta el archivo `main.py`.
3. Asegurate de tener la extension de python en el programa y de colocar la carpeta como de confianza para que te permita ejecutarlo.


5. Navega por las opciones del **1 al 11** desde la consola. Los cambios en los prompts, el reporte JSON y el historial se guardan en la carpeta `datos/`.

---

## Documentación y evidencias

- Algoritmo inicial y diseño en `diseno/evaluar_prompt.psc`.
- Registro de prompts usados con IA, técnica *few-shot*, *chain-of-thought*, corrección de errores y declaración de ambos integrantes en `bitacora_ia.md`.s.
