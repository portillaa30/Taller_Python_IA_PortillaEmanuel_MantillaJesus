import archivos
import menu

CARPETA_DATOS = "datos"
RUTA_PROMPTS = "datos/prompts.csv"
RUTA_CRITERIOS = "datos/criterios.json"
RUTA_REPORTE = "datos/reporte_prompts.json"
RUTA_HISTORIAL = "datos/historial.txt"


def iniciar_programa():
    """Prepara los archivos iniciales y ejecuta el menu principal del programa."""
    archivos.preparar_carpeta_datos(CARPETA_DATOS)
    archivos.agregar_historial(RUTA_HISTORIAL, "Inicio del programa")

    criterios = archivos.cargar_criterios_json(RUTA_CRITERIOS)
    prompts = archivos.cargar_prompts_csv(RUTA_PROMPTS)

    try:
        menu.ejecutar_menu(
            prompts=prompts,
            criterios=criterios,
            ruta_prompts=RUTA_PROMPTS,
            ruta_reporte=RUTA_REPORTE,
            ruta_historial=RUTA_HISTORIAL,
        )
    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario.")
        archivos.agregar_historial(RUTA_HISTORIAL, "Interrupcion por teclado")
    except Exception as error:
        print(f"\nOcurrio un error inesperado: {error}")
        archivos.agregar_historial(RUTA_HISTORIAL, f"Error inesperado: {error}")
    finally:
        archivos.agregar_historial(RUTA_HISTORIAL, "Fin del programa")


if __name__ == "__main__":
    iniciar_programa()