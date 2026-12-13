# Registro de experimentos

Solo se registran resultados **medidos**; las estimaciones se marcan como tales.

| ID | Fecha | Modelo | Datos | Configuración | Métricas | Conclusión |
|---|---|---|---|---|---|---|
| E00 | 2026-12-12 | RAG BM25 | 8 preguntas sobre el corpus (24 fragmentos) | k=5 | acierto@1 = 0.750 · acierto@5 = 0.875 · MRR = 0.812 | Línea base del recuperador; ampliar las preguntas con el usuario objetivo |
| E01 | pendiente | YOLOv8n COCO (línea base) | prueba agrupada | zero-shot, conf=0.25, imgsz=640 | pendiente | — |
| E02 | pendiente | YOLOv8n ajustado | entrenamiento/validación agrupados | epochs=50, imgsz=640, batch=16, lr0=0.01, seed=42 | pendiente | — |
| E03 | pendiente | YOLOv8n ajustado | fotos locales (prueba de dominio) | igual que E02 | pendiente | — |

**Nota sobre la línea base COCO:** COCO incluye `bottle` y `cup`, pero no tiene redes, neumáticos ni fragmentos plásticos. Para comparar con el modelo ajustado, se evalúa solo en las clases que se pueden mapear o se reporta como mAP por clase.
