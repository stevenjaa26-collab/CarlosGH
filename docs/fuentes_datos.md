# Fuentes de datos

El detalle operativo (estructura de carpetas, partición y comandos) está en [`data/README.md`](../data/README.md).

| Fuente | Escenario que cubre | Formato | Licencia | Volumen | Uso |
|---|---|---|---|---|---|
| TACO | Litoral y residuos en tierra | Imágenes + anotación COCO | CC BY 4.0 | por confirmar | Entrenamiento y validación |
| SeaClear Marine Debris | Agua (fondo y superficie) | Imágenes + anotación por objeto | por verificar | por confirmar | Entrenamiento y validación |
| Fotos locales del grupo | Muelles y playas pesqueras del Perú | JPG + etiquetas YOLO (a anotar) | propia | por capturar | Prueba de dominio (no se usan para entrenar) |
| Compendio normativo ambiental | — | DOCX → JSONL | elaboración del grupo a partir de normas públicas | 24 fragmentos | Corpus del RAG |

## Pendientes

- [ ] Descargar TACO y SeaClear y registrar el volumen real (imágenes, instancias por clase).
- [ ] Confirmar la licencia de SeaClear en la página oficial del dataset.
- [ ] Tomar fotos propias en un desembarcadero (con georreferencia y escala) y anotarlas.
- [ ] Ejecutar `src/project/data.py` y registrar la partición en el README (sección 3).
