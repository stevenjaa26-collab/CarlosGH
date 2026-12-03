# Fuentes de datos

| Conjunto | Procedencia y uso previsto | Formato | Licencia | Volumen real disponible | Observación |
|---|---|---|---|---|---|
| SeaClear Marine Debris Dataset | Dataset científico de residuos marinos captados con ROV; 8 610 imágenes y 40 categorías (incluye residuos, animales, plantas y partes del robot). | Imágenes 1920×1080 + anotaciones COCO (.json) | CC BY 4.0 (según el repositorio 4TU.ResearchData) | Pendiente: completar tras la descarga | Imágenes submarinas: hay que seleccionar las clases de residuos y documentar el cambio de dominio. |
| TACO (Trash Annotations in Context) | Imágenes de residuos en contextos reales, con anotaciones para detección y segmentación. | Anotaciones COCO | Pendiente de verificar | Pendiente: completar tras la descarga | Revisar categorías y compatibilidad de las anotaciones con el problema. |
| Fotografías locales | Imágenes propias de zonas costeras o pesqueras, recopiladas con autorización cuando corresponda. | JPG/PNG, por etiquetar | Propias / con permiso | 0 por ahora (meta: 300–500) | Necesarias para comprobar la adaptación al contexto peruano. |

## Enlaces

- SeaClear, artículo: Đuraš, A., Wolf, B. J., Ilioudi, A., Palunko, I., & De Schutter, B. (2024). A Dataset for Detection and Segmentation of Underwater Marine Debris in Shallow Waters. *Scientific Data, 11*, 921. https://doi.org/10.1038/s41597-024-03759-2
- SeaClear, datos: https://doi.org/10.4121/4f1dff25-e157-4399-a5d4-478055461689.v1
- TACO, artículo: Proença, P. F., & Simões, P. (2020). https://doi.org/10.48550/arXiv.2003.06975
- TACO, repositorio: https://github.com/pedropro/TACO

## Corpus del RAG

Normativa ambiental peruana y documentos técnicos institucionales pertinentes, con metadatos y enlaces verificables. El corpus del RAG **no** es el conjunto de entrenamiento del detector.

## Pendientes

- [ ] Descargar los datasets y verificar licencias y condiciones de uso.
- [ ] Registrar el volumen real de imágenes por clase.
- [ ] Definir las clases finales y la guía de etiquetado.
