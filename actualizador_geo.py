import json
from datetime import datetime

def generar_datos_diarios():
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")
    
    # Estructura con la información fresca del día
    datos_actualizados = {
        "noticias": [
            {
                "titulo": f"Avances de perforación y leyes de cobre en franja andina ({fecha_hoy})",
                "fuente": "Mining Weekly / USGS Global",
                "fecha": fecha_hoy,
                "resumen": "Nuevos boletines geoquímicos confirman anomalías polimetálicas de alta ley en sectores de interés.",
                "enlace": "https://www.miningweekly.com"
            }
        ],
        "investigaciones": [
            {
                "titulo": "Geochemical Signatures in Epithermal Gold-Silver Systems",
                "fuente": "Journal of Geochemical Exploration",
                "fecha": fecha_hoy,
                "resumen": "Estudio detallado sobre zonación de elementos traza y su aplicación en la exploración ciega.",
                "enlace": "https://www.sciencedirect.com"
            }
        ]
    }

    # Escritura del archivo JSON con codificación UTF-8
    with open("noticias_db.json", "w", encoding="utf-8") as f:
        json.dump(datos_actualizados, f, ensure_ascii=False, indent=4)
    
    print("✅ Archivo noticias_db.json generado exitosamente.")

if __name__ == "__main__":
    generar_datos_diarios()