**ESCUELA DE POSGRADO  
PROYECTO APLICADO DE INTELIGENCIA ARTIFICIAL**

**PROPUESTA PARA EL CHECKPOINT 1 (CP1)**

**Sistema inteligente para la detección y clasificación de residuos sólidos en zonas costeras de influencia pesquera mediante YOLOv8 y generación de informes ambientales con RAG**

Especialización en Ciencia de Datos  
Universidad Peruana Unión (UPeU)  
Periodo académico 2026–2027  
  
Integrantes: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Docente: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

*Versión preliminar para discusión y validación del profesor*

# Resumen ejecutivo

Se propone desarrollar un prototipo de inteligencia artificial para detectar y clasificar residuos sólidos visibles en fotografías tomadas en zonas costeras de influencia pesquera. El componente de visión artificial utilizará YOLOv8n con pesos preentrenados y ajuste fino sobre imágenes anotadas. Una segunda capa, basada en recuperación aumentada por generación (RAG) y un modelo de lenguaje (LLM), consultará un corpus de documentos ambientales y ayudará a elaborar un reporte preliminar con referencias documentales. El sistema será una herramienta de apoyo y no sustituirá la inspección profesional ni determinará por sí solo infracciones o daños ambientales.

La propuesta se formula siguiendo los siete componentes solicitados para el CP1 en el documento “Proyecto aplicado de Inteligencia Artificial” de UPeU: problema y beneficiario; solución y alcance; artículo base; modelo preentrenado; conjunto de datos; viabilidad técnica; y plan de adaptación y evaluación.

# 1. Tema y título propuesto

Título: Sistema inteligente para la detección y clasificación de residuos sólidos en zonas costeras de influencia pesquera mediante YOLOv8 y generación de informes ambientales con RAG.

El tema se selecciona por su aplicación potencial en la gestión ambiental de espacios vinculados con actividades pesqueras, la posibilidad de trabajar con imágenes y modelos preentrenados, y la oportunidad de integrar una capa generativa documental. La delimitación final deberá considerar la disponibilidad de fotografías representativas de los lugares que se desea estudiar.

# 2. Problema y beneficiario

## 2.1. Descripción del problema

En zonas costeras vinculadas con actividades pesqueras pueden observarse residuos sólidos, por ejemplo, envases, bolsas, botellas, fragmentos de plástico y materiales asociados a actividades marítimas. La identificación y clasificación visual de estos elementos puede requerir tiempo del personal técnico y producir registros heterogéneos si no existe un procedimiento sistemático de documentación.

El proyecto plantea evaluar si un modelo de detección de objetos, adaptado con imágenes etiquetadas, puede apoyar la identificación y el conteo de residuos visibles en fotografías. Además, se propone incorporar una capa RAG que recupere documentos ambientales pertinentes y apoye la redacción de un reporte preliminar.

## 2.2. Cliente y beneficiarios

- Cliente de diseño: unidad o responsable de gestión ambiental de un desembarcadero pesquero (escenario ficticio para el prototipo, salvo que el grupo consiga un usuario real).

- Usuarios potenciales: inspectores ambientales, responsables de gestión ambiental, administradores de desembarcaderos y personal técnico que elabora reportes.

- Beneficio esperado: agilizar la organización de evidencia fotográfica y estandarizar un primer registro de residuos visibles, manteniendo la validación humana.

## 2.3. Evidencia inicial que debe recopilar el grupo

1.  Reunir fotografías de residuos sólidos en zonas costeras o instalaciones pesqueras, verificando que se permita su uso.

2.  Describir mediante observación el proceso actual de inspección, registro y elaboración de reportes.

3.  Realizar, si es posible, una entrevista breve a un profesional o usuario potencial. No consignar entrevistas ni observaciones como realizadas hasta contar con evidencia.

## 2.4. Pregunta orientadora del proyecto

¿En qué medida un sistema basado en YOLOv8 ajustado con imágenes etiquetadas y una capa RAG puede apoyar la detección y clasificación de residuos sólidos visibles en fotografías de zonas costeras de influencia pesquera y la elaboración de reportes preliminares documentados?

# 3. Solución propuesta y alcance

## 3.1. Funcionamiento previsto

| **Etapa**               | **Descripción**                                                                                             |
|-------------------------|-------------------------------------------------------------------------------------------------------------|
| Entrada                 | Fotografía JPG o PNG; fecha y ubicación/sector ingresados por el usuario; observaciones opcionales.         |
| Preprocesamiento        | Validación del archivo, redimensionamiento y normalización según los requisitos del detector.               |
| Visión artificial       | YOLOv8n detecta objetos y devuelve clase, ubicación en la imagen y confianza.                               |
| Recuperación documental | RAG busca fragmentos pertinentes en documentos ambientales incorporados al corpus.                          |
| Generación              | El LLM redacta un reporte preliminar que distingue las detecciones del modelo de la información documental. |
| Salida                  | Imagen anotada, resumen de detecciones y reporte preliminar con referencias a los documentos recuperados.   |

## 3.2. Alcance incluido

- Detección de un conjunto acotado de clases de residuos visibles, definido según las categorías y datos disponibles.

- Conteo de objetos detectados por clase, sujeto a las limitaciones de detección y a posibles objetos superpuestos.

- Visualización de cajas delimitadoras, etiquetas y puntuaciones de confianza.

- Consulta de un corpus documental mediante RAG.

- Generación de un reporte preliminar revisable por una persona.

## 3.3. Fuera del alcance

- Análisis químico o microbiológico del agua, suelo o sedimentos.

- Medición de toxicidad, concentración de contaminantes o daño ecológico.

- Determinación automática de infracciones, responsabilidades o sanciones.

- Estimación automática de daño ambiental o valorización económica a partir de una fotografía.

- Fiscalización autónoma o sustitución del criterio profesional.

Advertencia: la detección visual solo permite reconocer objetos que aparecen en la imagen y que el modelo puede distinguir. No demuestra por sí misma la composición del material, su peligrosidad, su origen ni el impacto ambiental que pudiera ocasionar.

# 4. Artículo científico base

Artículo candidato: “Optimized YOLOV8: An efficient underwater litter detection using deep learning”. Ain Shams Engineering Journal (2025). DOI: https://doi.org/10.1016/j.asej.2024.103227.

Justificación de selección: el trabajo aborda la detección de residuos mediante la familia YOLOv8 y constituye una referencia metodológica pertinente para estudiar detección de objetos y ajuste fino. La aplicación propuesta no debe asumir que el rendimiento obtenido en imágenes submarinas se transfiere automáticamente a fotografías terrestres o de desembarcaderos.

Componentes que se analizarán y, cuando corresponda, adaptarán: uso de pesos preentrenados, preparación de datos anotados, configuración de entrenamiento, evaluación con métricas de detección y análisis de errores.

Estado: artículo candidato pendiente de lectura integral, comprobación de disponibilidad del texto y validación expresa del profesor. El mismo artículo deberá utilizarse en la presentación del 20/12/2026.

# 5. Modelo preentrenado y capa generativa

## 5.1. Modelo de visión artificial

| **Elemento**     | **Propuesta inicial**                                                                                                                      |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Arquitectura     | YOLOv8                                                                                                                                     |
| Variante         | YOLOv8n (variante pequeña)                                                                                                                 |
| Pesos iniciales  | yolov8n.pt                                                                                                                                 |
| Tarea            | Detección de objetos                                                                                                                       |
| Preentrenamiento | Pesos publicados para la tarea de detección sobre COCO                                                                                     |
| Framework        | PyTorch y paquete Ultralytics                                                                                                              |
| Adaptación       | Fine-tuning con imágenes del dominio y etiquetas compatibles                                                                               |
| Licencia         | Verificar y documentar la licencia aplicable a la versión de Ultralytics utilizada (AGPL-3.0; existen condiciones comerciales Enterprise). |

YOLOv8n se propone como punto de partida por su tamaño relativamente reducido. La variante y la versión exacta del software deberán fijarse en el repositorio para permitir la reproducibilidad.

## 5.2. Modelo de lenguaje y RAG

- LLM candidato: Qwen2.5-1.5B-Instruct, sujeto a comprobar compatibilidad, licencia y recursos disponibles al momento de implementación.

- Arquitectura: generación aumentada por recuperación (RAG).

- Corpus: normativa ambiental peruana y documentos técnicos institucionales pertinentes, con metadatos y enlaces verificables.

- Proceso: dividir documentos en fragmentos, generar embeddings, almacenar los vectores, recuperar los fragmentos relevantes y entregar ese contexto al LLM.

- Función: redactar un reporte preliminar, explicar las detecciones y citar los documentos recuperados.

El RAG no sustituye el conjunto de entrenamiento del detector: las imágenes anotadas se utilizarán para entrenar/evaluar YOLO, mientras que los documentos constituirán el corpus de consulta del RAG.

# 6. Conjunto de datos base

| **Conjunto**        | **Procedencia y uso previsto**                                                                                    | **Observación**                                                                         |
|---------------------|-------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| SeaClear            | Dataset científico de residuos marinos; el artículo asociado informa 8 610 imágenes y 40 categorías.              | Parte de las imágenes son submarinas; comprobar clases, anotaciones, acceso y licencia. |
| TACO                | Trash Annotations in Context; imágenes de residuos en contextos reales y anotaciones para detección/segmentación. | Revisar categorías y compatibilidad de anotaciones con el problema.                     |
| Fotografías locales | Imágenes propias de zonas costeras o pesqueras, recopiladas con autorización cuando corresponda.                  | Necesarias para comprobar la adaptación al contexto peruano.                            |

Enlaces de consulta:

- SeaClear: https://doi.org/10.1038/s41597-024-03759-2

- TACO – artículo: https://doi.org/10.48550/arXiv.2003.06975

- TACO – repositorio: https://github.com/pedropro/TACO

Meta operativa propuesta: recolectar entre 300 y 500 fotografías locales si el acceso y el tiempo lo permiten. Esta cifra es una meta de trabajo, no un volumen de datos actualmente disponible ni una garantía de suficiencia estadística.

## 6.1. Preparación de datos

4.  Descargar los conjuntos de datos y revisar sus condiciones de uso.

5.  Inspeccionar imágenes, etiquetas, categorías y calidad de las anotaciones.

6.  Seleccionar un conjunto reducido de clases que tenga sentido para el escenario pesquero.

7.  Convertir las anotaciones al formato requerido por YOLO, preservando la correspondencia entre imagen y etiqueta.

8.  Etiquetar las fotografías locales con un criterio consistente y revisar una muestra para control de calidad.

9.  Separar entrenamiento, validación y prueba; evitar que imágenes duplicadas o casi idénticas aparezcan en particiones distintas.

10. Documentar origen, licencia, cantidad de imágenes por clase y transformaciones realizadas.

# 7. Viabilidad técnica del entrenamiento

| **Parámetro**         | **Configuración inicial propuesta**                                            |
|-----------------------|--------------------------------------------------------------------------------|
| Entorno               | Google Colab, si hay GPU disponible                                            |
| GPU objetivo          | NVIDIA T4 u otra GPU disponible en la sesión                                   |
| Modelo                | YOLOv8n                                                                        |
| Resolución            | 640 × 640 píxeles                                                              |
| Batch inicial         | 8; reducir si aparece falta de memoria                                         |
| Épocas iniciales      | 20–30 para prueba piloto                                                       |
| Parámetros del modelo | Aproximadamente 3,2 millones para YOLOv8n; confirmar según versión             |
| Estrategia            | Fine-tuning desde pesos preentrenados                                          |
| Alternativa           | Reducir batch, resolución o subconjunto de datos; utilizar otra GPU disponible |

Los valores anteriores son una configuración inicial de planificación, no resultados medidos. El tiempo de entrenamiento y la memoria de GPU se estimarán con una prueba piloto y se actualizarán en el CP2. No se debe presentar una estimación como si fuera un resultado experimental.

## 7.1. Código inicial de referencia

```python
from ultralytics import YOLO

# Cargar pesos preentrenados
model = YOLO("yolov8n.pt")

# Ajuste fino con el conjunto anotado
results = model.train(
    data="residuos.yaml",
    epochs=25,
    imgsz=640,
    batch=8,
    device=0,
    project="proyecto_ambiental",
    name="yolov8_ajustado",
)

# Evaluación del modelo entrenado
metrics = model.val()
print(metrics)
```

# 8. Plan de adaptación y evaluación

## 8.1. Línea base

Evaluar el modelo preentrenado sin ajuste fino en el conjunto de prueba definido para el proyecto, siempre que las categorías y el formato permitan una comparación válida. Si no existe correspondencia directa entre las clases de COCO y las clases del proyecto, documentar esa limitación y definir una línea base comparable, por ejemplo, una configuración inicial entrenada con el mismo protocolo.

## 8.2. Modelo ajustado

Ajustar YOLOv8n con los datos de entrenamiento. Los hiperparámetros se registrarán en un archivo de configuración y se mantendrán controlados para permitir la reproducción del experimento.

## 8.3. Métricas

| **Métrica**          | **Interpretación**                                                 |
|----------------------|--------------------------------------------------------------------|
| Precision            | Proporción de detecciones positivas que son correctas.             |
| Recall               | Proporción de objetos reales que el modelo consigue detectar.      |
| mAP@0.5              | Media de precisión promedio con IoU de 0,5.                        |
| mAP@0.5:0.95         | Media de precisión promedio en varios umbrales IoU.                |
| Tiempo de inferencia | Tiempo requerido para procesar una imagen en el entorno de prueba. |

## 8.4. Evaluación de la capa RAG

- Pertinencia: comprobar si los fragmentos recuperados responden a la consulta.

- Fidelidad: comprobar que las afirmaciones generadas estén respaldadas por los documentos.

- Trazabilidad: comprobar que las referencias permitan localizar el documento fuente.

- Pruebas de preguntas sin respuesta: el sistema debe reconocer cuando el corpus no contiene información suficiente.

## 8.5. Riesgos y medidas

| **Riesgo**                                         | **Medida de mitigación**                                                             |
|----------------------------------------------------|--------------------------------------------------------------------------------------|
| Pocas imágenes locales                             | Ampliar la recolección y limitar el número de clases.                                |
| Diferencias entre imágenes submarinas y terrestres | Separar dominios, documentar el cambio de dominio y validar con fotografías locales. |
| Etiquetas inconsistentes                           | Definir una guía de anotación y revisar muestras.                                    |
| GPU insuficiente                                   | Reducir batch/resolución, usar un subconjunto o una GPU alternativa.                 |
| Alucinaciones del LLM                              | RAG con citas, pruebas de fidelidad y revisión humana.                               |
| Uso indebido de imágenes/documentos                | Verificar licencias, permisos y datos personales.                                    |

# 9. Plan de trabajo y cronograma

| **Etapa**                 | **Fecha indicada en el curso**               | **Producto esperado**                                             |
|---------------------------|----------------------------------------------|-------------------------------------------------------------------|
| CP1                       | 04/12/2026 (Git) y 06/12/2026 (presentación) | Problema, cliente, artículo, modelo, datos, viabilidad y plan.    |
| CP2                       | 11/12/2026 (Git) y 13/12/2026 (presentación) | Datos preparados, particiones sin fuga y línea base.              |
| Presentación del artículo | 20/12/2026                                   | Análisis crítico del artículo y relación con el proyecto.         |
| CP3                       | 25/12/2026 (Git) y 27/12/2026 (presentación) | Fine-tuning, comparación con línea base y análisis de errores.    |
| CP4                       | 01/01/2027 (Git) y 03/01/2027 (presentación) | Prototipo integrado con modelo ajustado y capa RAG/LLM.           |
| Presentación final        | 09/01/2027                                   | Demostración, defensa técnica, repositorio e informe en Overleaf. |

# 10. Organización del repositorio y entregables CP1

Estructura sugerida del repositorio:

```
proyecto-residuos-ia/
├── README.md
├── docs/
│ ├── propuesta_CP1.md
│ ├── articulo_base.md
│ └── fuentes_datos.md
├── data/
│ ├── raw/ # No subir datos con restricciones
│ ├── processed/
│ └── README.md
├── notebooks/
│ └── exploracion_datos.ipynb
├── src/
│ ├── train.py
│ ├── evaluate.py
│ └── inference.py
├── rag/
│ ├── corpus/
│ └── pipeline.py
├── app/
├── requirements.txt
└── .gitignore
```

Lista de verificación de la entrega:

- Título y descripción del problema.

- Cliente/beneficiarios y evidencia inicial.

- Solución, entradas, salidas y alcance.

- Artículo base con título, autores, año y DOI/URL; lectura y validación pendientes documentadas.

- Modelo preentrenado, versión, pesos, licencia y tarea original.

- LLM previsto y arquitectura RAG.

- Dataset: fuente, acceso, licencia, formato, volumen real disponible y etiquetas.

- Viabilidad técnica: entorno, parámetros, GPU, estimación de tiempo y plan alternativo.

- Plan de adaptación, línea base, métricas y riesgos.

- Distribución de responsabilidades y README.

- Pull Request abierto para revisión del profesor.

# 11. Guion sugerido para la presentación breve (5 minutos)

| **Diapositiva** | **Contenido**                          | **Tiempo**  |
|-----------------|----------------------------------------|-------------|
| 1               | Título, contexto y problema            | 45 segundos |
| 2               | Cliente, beneficiario y solución       | 45 segundos |
| 3               | Artículo científico y modelo YOLOv8n   | 60 segundos |
| 4               | Datos, arquitectura YOLO + RAG + LLM   | 90 segundos |
| 5               | Viabilidad, evaluación, riesgos y plan | 60 segundos |

# 12. Referencias y recursos para verificar

11. “Optimized YOLOV8: An efficient underwater litter detection using deep learning”. Ain Shams Engineering Journal (2025). https://doi.org/10.1016/j.asej.2024.103227

12. “A Dataset for Detection and Segmentation of Underwater Marine Debris in Shallow Waters”. Scientific Data (2024). https://doi.org/10.1038/s41597-024-03759-2

13. Proença, P. F., & Simões, P. (2020). TACO: Trash Annotations in Context for Litter Detection. https://doi.org/10.48550/arXiv.2003.06975

14. TACO dataset repository. https://github.com/pedropro/TACO

15. Ultralytics YOLO documentation. https://docs.ultralytics.com/

16. Qwen2.5 model collection. https://huggingface.co/Qwen

17. Documento del curso: Proyecto aplicado de Inteligencia Artificial, Escuela de Posgrado, UPeU, 2026–2027 (PDF proporcionado por el estudiante).

# 13. Aspectos pendientes antes de presentar

- Confirmar con el profesor que el artículo base propuesto es aceptable y que el método puede adaptarse al escenario elegido.

- Descargar y leer íntegramente el artículo; verificar autores, año, DOI, datos, resultados y limitaciones en la fuente editorial.

- Comprobar que los datasets se puedan descargar y que sus licencias permitan el uso previsto.

- Precisar el área geográfica y conseguir fotografías locales representativas.

- Definir las clases finales de residuos y preparar una guía de etiquetado.

- Ejecutar una prueba piloto en Google Colab y registrar memoria, duración y errores.

- Confirmar la versión y licencia del software YOLO/Ultralytics y del LLM seleccionado.

- Completar los nombres de integrantes, docente y distribución de responsabilidades.

**FIN DE LA PROPUESTA PRELIMINAR**
