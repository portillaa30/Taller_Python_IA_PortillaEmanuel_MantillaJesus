# Bitácora de Uso de IA — Evaluador de Prompts en Python

- **Proyecto:** Evaluador de Prompts de IA por consola en Python
- **Repositorio:** `Taller_Python_IA_PortillaEmanuel_MantillaJesus`
- **Integrantes:** Emanuel Portilla y Jesús Mantilla
- **Fecha de entrega / sustentación:** 30 de noviembre de 2026

---

## Entrada 1 — Diseño del algoritmo base en PSeInt *chain-of-thought*
- **Tarea / objetivo:** estructurar la lógica inicial de evaluación de prompts en pseudocódigo antes de pasar a Python.
- **Prompt utilizado:**
  > "hola, tengo un proyecto de nivelacion sobre prompts de ia y hacer un programa sobre eso, a continuacion voy a adjuntar el documento donde se describe todo lo que se tiene que hacer, el trabajo es en grupos y toda la informacion que se tengamos que escribir o ingresar por parte de los dos integrantes que diga en el documento solicitamela y yo la ingresare, igualmente, es importante ir paso a paso, hagamoslo parecido a el proyecto que hicimos de acme clinic (paso por paso y separando una tarea compleja en simples)."
- **Resultado obtenido:** se obtuvo una base en PSeInt que se probó y depuró en `diseno/evaluar_prompt.psc` como primer commit de diseño antes de programar los módulos en Python.
- **Revisión y aprendizaje:** comprobar primero la lógica en PSeInt ayudó a ordenar las condiciones y los rangos antes de escribir el código en Python.

---

## Entrada 2 — Prompt con técnica *Few-Shot* (ejemplos de clasificación y salida)
- **Tarea / objetivo:** orientar la generación de ejemplos de prompts para probar las categorías de puntaje y técnicas.
- **Prompt utilizado:**
  > "Genera prompts breves de práctica sobre Python en formato de lista con máximo 4 ítems.
  > Ejemplo 1: Prompt deficiente -> 'Haz algo con listas y cosas así' (muy corto y ambiguo).
  > Ejemplo 2: Prompt bueno -> 'Actúa como tutor de Python. Explica cómo recorrer una lista con un índice en máximo 5 líneas usando un ejemplo de código.'
  > Ahora crea 2 ejemplos más sobre bucles y diccionarios siguiendo el mismo estilo."
- **Resultado obtenido:** se obtuvieron ejemplos claros que sirvieron de guía para redactar y diversificar los prompts propios en `datos/prompts.csv`.
- **Revisión y aprendizaje:** dar ejemplos concretos (*few-shot*) hace que el formato y el nivel de detalle de la respuesta sean mucho más predecibles.

---


## Entrada 3 — Prompt con técnica *Chain-of-Thought* (razonamiento paso a paso)
-**Tarea/objetivo:** establecer las reglas logicas de la validacion y calificacion del prompt dentro del programa, tambien ingresar los nombres de los participantes
-**Prompt utilizado:**
"los datos son: nombre del primer integrante: Emanuel Portilla, nombre del segundo integrante: Jesus Mantilla

Los parametros son los siguientes: cada prompt debe consistir en la estructura de instruccion (define con claridad lo que debe hacer el modelo)

contexto (informacion adicional que orienta la respuesta, no siempre es necesaria, pero si se pone al modelo en una situacion hipotetica sirve para una mejor orientacion), datos de entrada( informacion necesaria con la que el modelo trabaja) indicador de salida (el formato en el que el modelo entrega la informacion), su evaluacion depende si consigue cuumplir con consejos ideales como lo son que sea simple al principio(que divida las tareas complejas en simples) claridad(que se entienda facilmente a traves de redaccion empleano verbos y gramatica correcta, a que se quiere llegar o que quiere obtener el usuario con el prompt) especificidad( tratar de dejar la menor cantidad de huecos interpretativos, evitando la ambiguedad)."
-**Resultado obtenido:** Se obtuvo la señal de comprension de la ia para poder proceder con la elaboracion del codigo 
-**Revision y Aprendizaje:** Estipular reglas preetablecidas al modelo para que a partir de ellas genere un codigo funcional con los requerimientos


## Entrada 4 —  2 Prompts con técnica *Chain-of-Thought* (razonamiento paso a paso)
- **Tarea / objetivo:** analizar cómo evitar funciones complejas o fuera del alcance del curso en los módulos del proyecto.
- **Prompt utilizado:**
  > "Otra cosa, recuerda que las funciones y metodos empleados en el programa deben ser los que dice el documento y lo que ya habiamos visto asi que revisa tambien que todo este dentro del rango tematico que exige el documento, porque si no sabemos sustentar bien pues se nos baja puntos","pero el resto de los modulos siento que deberIamos corregirlos en cierta forma porque usa metodos dificiles de explicar, si quieres, podemos hacer o mismo de los pasos pero reconstruyendo el programa por cada archivo que te mande con el rango tematico que ya te dije"
- **Resultado obtenido:** se estructuró la lógica de comparación y el ordenamiento por inserción en `ordenamiento.py` y el cálculo de extremos en `reportes.py` usando ciclos `for` y `while` y condicionales básicos.
- **Revisión y aprendizaje:** pedir un razonamiento paso a paso permite detectar más rápido qué partes son sencillas de defender en una sustentación y cuáles conviene simplificar.

---

## Entrada 5 — Estructuracion del desarrollo del programa por pasos y division de tareas
-**Tarea/objetivo:** Crear el programa a traves del paso a paso manifestado en la entrada 3
-**Prompt utilizado:** #se usaron pequeños prompts como "siguiente paso" o "continua" para realizar el proceso de chain-of-thought del modelo
-**Resultado obtenido:** se obtuvo el codigo mediante el proceso anteriormente descrito, obviamente con validaciones humanas, pruebas respectivas y correcciones en los momentos necesarios
-**Revision y aprendizaje:** se observo como funciona y se estructura una cadena de pensamiento en un modelo, reconociendo que este puede cometer errores y necesitan una auditoria  y posterior correccion de manera consciente.

---

## Declaración de autoría y uso responsable
Los integrantes **Emanuel Portilla** y **Jesús Mantilla** declaramos que el código final, los prompts propios del archivo `datos/prompts.csv` y las explicaciones del proyecto en el repositorio `Taller_Python_IA_PortillaEmanuel_MantillaJesus` fueron revisados, probados y comprendidos por ambos, asumiendo responsabilidad conjunta sobre su funcionamiento y su sustentación.

- **Firma / conformidad:** Emanuel Portilla
- **Firma / conformidad:** Jesús Mantilla