# Descripción PEAS del agente (actividad de la Sesión 1)

| PEAS | Sistema de detección de residuos + reporte RAG |
|---|---|
| **Desempeño (P)** | Detector: precision, recall, mAP@0.5, mAP@0.5:0.95 y tiempo de inferencia. RAG: pertinencia, fidelidad, trazabilidad de las citas y abstención cuando el corpus no tiene información suficiente. |
| **Entorno (E)** | Zonas costeras de influencia pesquera / desembarcadero; fotografías; corpus de normativa ambiental; inspectores y responsables de gestión ambiental. |
| **Actuadores (A)** | Imagen anotada (cajas, clase, confianza), conteo por clase y reporte preliminar con referencias documentales. |
| **Sensores (S)** | Fotografía JPG/PNG, fecha, ubicación/sector y observaciones opcionales del usuario. |

## Propiedades del entorno

| Propiedad | Clasificación | Justificación |
|---|---|---|
| Observable | Parcialmente | Solo se ve lo que aparece en la foto; hay oclusiones y objetos superpuestos. |
| Determinista | Estocástico | Varían la iluminación, el ángulo y el estado de los residuos; la generación del LLM no es determinista. |
| Episódico / secuencial | Episódico | Cada fotografía se analiza de forma independiente. |
| Estático / dinámico | Estático | La imagen no cambia mientras se procesa. |
| Discreto / continuo | Continuo (imagen) / discreto (texto) | Píxeles y coordenadas continuas; tokens discretos en el reporte. |
| Agentes | Uno | El sistema, con validación humana del reporte. |
