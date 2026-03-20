from googlesearch import search
import time

def ejecutar_dork(query, num_results=10):
    print(f"\n--- Buscando: {query} ---")
    try:
        # Pausa para evitar bloqueos de Google (Rate Limiting)
        for i, resultado in enumerate(search(query, num_results=num_results, lang="es"), 1):
            print(f"{i}. {resultado}")
            time.sleep(2) 
    except Exception as e:
        print(f"Error en la búsqueda: {e}")

if __name__ == "__main__":
    # Datos de entrada basados en el informe académico
    nombre_objetivo = "Victor Manuel Sanchez Ramirez"
    
    # Lista de Dorks definidos en la metodología del proyecto
    dorks = [
        f'allintext:"{nombre_objetivo}" site:gov.co',
        f'"{nombre_objetivo}" filetype:pdf',
        f'intitle:"{nombre_objetivo}"',
        f'site:ramajudicial.gov.co "{nombre_objetivo}"'
    ]

    print(f"Iniciando auditoría de huella digital para: {nombre_objetivo}")
    
    for dork in dorks:
        ejecutar_dork(dork)
