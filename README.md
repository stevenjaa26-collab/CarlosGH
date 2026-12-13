# Costa Limpia AI

**Sistema inteligente para la detección y clasificación de residuos sólidos en zonas costeras de influencia pesquera mediante YOLOv8 y generación de informes ambientales con RAG**

| | |
|---|---|
| **Grupo** | gXX *(por completar)* |
| **Integrantes** | Carlos *(apellidos y `@usuario` por completar)* · *(por completar)* |
| **Docente** | Dr. Marcondes Ricarte · Especialización en Ciencia de Datos · UPeU · 2026–2027 |
| **Cliente** | Unidad de gestión ambiental de un desembarcadero pesquero (escenario de diseño ficticio, salvo que se consiga un usuario real) |
| **Modalidad** | Multimodal: visión computacional (YOLOv8n ajustado) + LLM con RAG normativo y agente |
| **Estado** | CP1 ◐ (artículo pendiente de validación) · CP2 ◐ · Artículo ☐ · CP3 ☐ · CP4 ◐ (esqueleto) · Final ☐ |

---

## 1. Problema y cliente (CP1)

En zonas costeras vinculadas con actividades pesqueras se acumulan residuos sólidos visibles: envases, bolsas, botellas, fragmentos de plástico, redes y cabos en desuso, neumáticos y madera. El compendio del grupo distingue tres escenarios con dinámicas propias: **litoral** (depósito intermareal y fragmentación hacia microplásticos), **muelle** (retención en pilotes, espigones y esquinas con baja renovación de agua) y **agua** (plásticos flotantes en frentes de convergencia y desembocaduras). Identificar y clasificar estos residuos consume tiempo técnico y genera registros heterogéneos cuando no hay un procedimiento sistemático de documentación.

**Pregunta orientadora:** ¿en qué medida un sistema basado en YOLOv8 ajustado con imágenes etiquetadas y una capa RAG puede apoyar la detección y clasificación de residuos sólidos visibles en fotografías de zonas costeras de influencia pesquera y la elaboración de reportes preliminares documentados?

**Usuarios:** inspectores ambientales, responsables de gestión ambiental, administradores de desembarcaderos y personal técnico que elabora reportes.

**Métricas de éxito:**
- **Visión:** `mAP@0.5`, `mAP@0.5:0.95`, precisión, exhaustividad y F1 por clase sobre una partición de prueba agrupada sin fuga, más una prueba de dominio con fotos locales.
- **RAG + agente:** acierto@k y MRR del recuperador, fidelidad de las citas normativas, tasa de detección de *prompt injection* y validación práctica con al menos un usuario del perfil objetivo.

**PEAS del agente** (detalle en [`docs/peas.md`](docs/peas.md))

| Desempeño | Entorno | Actuadores | Sensores |
|---|---|---|---|
| mAP@0.5 por clase, acierto@k y MRR del RAG, fidelidad de citas, 0 reportes sin validación humana | Muelles, dársenas, playas y superficie de agua de desembarcaderos del Perú; oficina de gestión ambiental | Imagen anotada, conteo por clase, reporte preliminar con citas y alertas | Fotografía JPG/PNG, fecha, sector, escenario y observaciones del inspector |

**Fuera del alcance:** análisis químicos, medición de toxicidad o daño ecológico, determinación automática de infracciones o sanciones, valorización económica y sustitución del criterio profesional.

---

## 2. Artículo científico base (CP1 · pendiente de validación del profesor)

- **Referencia:** F. Rehman, M. Rehman, M. Anjum y A. Hussain, *"Optimized YOLOV8: An efficient underwater litter detection using deep learning,"* *Ain Shams Engineering Journal*, vol. 16, no. 1, Art. no. 103227, 2025. https://doi.org/10.1016/j.asej.2024.103227
- **Idea central:** aplicar y optimizar YOLOv8 para detectar residuos en medio acuático.
- **Qué reproducimos o adaptamos:** el ajuste fino de un YOLOv8 preentrenado (variante *nano*, por recursos) sobre imágenes de residuos, evaluado con mAP. Agregamos lo que el artículo no cubre: una capa RAG + LLM que traduce las detecciones en un reporte con citas normativas peruanas. Detalle en [`docs/articulo_base.md`](docs/articulo_base.md).

---

## 3. Datos (CP2)

Se mantienen separados los tres tipos de datos que exige la guía (detalle en [`data/README.md`](data/README.md)):

1. **Conjunto de datos base (visión):** TACO (CC BY 4.0) + SeaClear Marine Debris (licencia por verificar), con fotos locales propias como prueba de dominio. *Volumen real: pendiente tras la descarga.*
   - **Clases:** 8 clases (`botella_plastico`, `bolsa_plastico`, `envase_rigido`, `fragmento_plastico`, `red_cabo_pesca`, `neumatico`, `madera`, `otro_residuo`) con mapeo automático desde las categorías originales ([`src/project/classes.py`](src/project/classes.py)).
   - **Partición sin fuga:** 80/10/10 agrupada por `fuente/escena` ([`src/project/data.py`](src/project/data.py)), con verificación automática de que ningún grupo cae en dos particiones.
   - **Fotos de referencia:** 36 imágenes de medios y web usadas solo como referencia visual; **no se versionan** porque no tenemos licencia para redistribuirlas.
2. **Corpus del RAG:** 24 fragmentos del *Compendio técnico y normativo ambiental* del grupo (escenarios, fichas, D.L. N.° 1278, D.S. N.° 014-2017-MINAM, NTP 900.058:2019, normas de pesca y portuarias, reglas operativas): [`data/corpus/normativa_residuos.jsonl`](data/corpus/normativa_residuos.jsonl).
3. **Base operativa:** registros de inspección que genera la app ([`data/sample/inspecciones_ejemplo.csv`](data/sample/inspecciones_ejemplo.csv), datos ficticios de ejemplo).

---

## 4. Línea base (CP2)

| Componente | Modelo | Métricas | Resultado |
|---|---|---|---|
| Detector | YOLOv8n preentrenado en COCO (zero-shot) | mAP@0.5 por clase en la prueba agrupada | *pendiente*. COCO no tiene redes, neumáticos ni fragmentos plásticos, lo que justifica el ajuste fino |
| Recuperador RAG | BM25 sobre 24 fragmentos, k=5 | acierto@1 / acierto@5 / MRR (8 preguntas) | **0.750 / 0.875 / 0.812** (medido, E00) |

---

## 5. Mejora sobre la línea base (CP3)

- **Mejora prevista:** ajuste fino completo de **YOLOv8n** (`epochs=50`, `imgsz=640`, `batch=16`, `lr0=0.01`, `seed=42`) en Google Colab (T4), con [`src/project/finetune.py`](src/project/finetune.py). Plan alternativo: congelar el *backbone* o usar un subconjunto de datos.

| Modelo | mAP@0.5 | mAP@0.5:0.95 | Δ vs. línea base |
|---|---|---|---|
| Línea base: YOLOv8n COCO | *pendiente* | *pendiente* | — |
| YOLOv8n ajustado (v1) | *pendiente* | *pendiente* | *pendiente* |
| YOLOv8n ajustado: fotos locales | *pendiente* | *pendiente* | *pendiente* |

---

## 6. Aplicación con LLM: RAG y agente (CP4)

```text
 usuario (inspector ambiental) → app/app.py (Gradio)
        │  foto + fecha + sector + escenario + observaciones
        ▼
 vision_models/inference.py   YOLOv8n → conteo por clase, confianza, cobertura
        │
        ▼
 rag_agent/agent.py  (orquestador)
   ├─► security.py     detecta y neutraliza prompt injection en los campos de texto
   ├─► tools.py        arma la consulta (escenario + clases) y alertas de calidad
   ├─► retriever.py    BM25 sobre el corpus normativo (top-k = 5)
   └─► llm_client.py   Qwen2.5-1.5B-Instruct vía API compatible OpenAI (Ollama)
                       └─ respaldo: plantilla determinista si no hay LLM
        │
        ▼
 Imagen anotada + reporte preliminar con citas [id] + alertas + marca de validación humana
```

- **Control humano:** el agente solo lee y redacta un borrador; no determina infracciones ni sanciones, y todo reporte lleva la marca de validación humana obligatoria.
- **Seguridad:** los campos del usuario se envían al LLM dentro de `<untrusted_input>`; la batería [`eval/security_tests.py`](eval/security_tests.py) detecta 7/7 ataques con 0/3 falsos positivos.

---

## 7. Resultados, riesgos y limitaciones (Final)

- **Hallazgos:** *pendiente.*
- **Riesgos y limitaciones previstos:**
  - Cambio de dominio: los datasets públicos son extranjeros, mientras que los muelles peruanos tienen otra iluminación, fondos y residuos.
  - Clases desbalanceadas, oclusión y objetos superpuestos en escenas densas.
  - Alucinaciones normativas: se mitigan con RAG citado, temperatura baja (0.2) y revisión humana.
  - El corpus normativo debe verificarse contra las normas oficiales (*El Peruano*, SPIJ) antes de la entrega final.
  - Privacidad: difuminar rostros y placas en las fotos propias.

---

## 8. Cómo ejecutar

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                # completar las variables (nunca subir .env)
python -m pytest                                    # pruebas: datos, RAG, agente y seguridad
python eval/rag_eval.py                             # evaluación del recuperador
python eval/security_tests.py                       # batería de prompt injection
PYTHONPATH=src python -m project.data               # partición sin fuga → data/processed/data.yaml
PYTHONPATH=src python -m project.finetune --data data/processed/data.yaml   # ajuste fino (GPU)
python app/app.py                                   # demo web (YOLOv8 + RAG)
```

Sin pesos ajustados, la app usa la línea base `yolov8n.pt` (Ultralytics la descarga sola). Sin servidor LLM, genera el reporte con la plantilla.

---

## 9. Informe final (Final)

- Overleaf (enlace de lectura): *pendiente*
- PDF: `docs/report/final-report.pdf`

---

## 10. Créditos y licencias

| Recurso | Origen | Licencia | Contribución del grupo |
|---|---|---|---|
| Ultralytics YOLOv8 | Ultralytics | AGPL-3.0 | Ajuste fino a 8 clases, partición sin fuga y evaluación |
| Qwen2.5-1.5B-Instruct | Alibaba Cloud (Qwen) | Apache-2.0 | Prompt de sistema, integración RAG y guardrails |
| TACO | Proença & Simões | CC BY 4.0 | Mapeo de categorías a la taxonomía del proyecto |
| SeaClear Marine Debris | Proyecto SeaClear | por verificar | Mapeo de categorías a la taxonomía del proyecto |
| Compendio normativo ambiental | Elaboración del grupo a partir de normas públicas | — | Redacción, fragmentación y corpus del RAG |
| Código del repositorio | Grupo | MIT ([`LICENSE`](LICENSE)) | Todo el código en `src/`, `vision_models/`, `rag_agent/`, `app/`, `eval/` y `tests/` |

---

## 11. Bitácora de entregas

| Entrega | PR | Tag | Fecha |
|---|---|---|---|
| CP1 | `#<n>` | `cp1` | 04/12/2026 |
| CP2 | `#<n>` | `cp2` | 11/12/2026 |
| CP3 | `#<n>` | `cp3` | 25/12/2026 *(entrega anticipada opcional)* |
| CP4 | `#<n>` | `cp4` | 01/01/2027 *(entrega anticipada opcional)* |
| Final | `#<n>` | `final` | 09/01/2027 |

## Estructura del repositorio

```
├── app/                 # Demo Gradio (CP4)
├── data/                # README, corpus del RAG y muestra (sin datos completos)
├── docs/                # Propuesta, artículo, PEAS, fuentes, decisiones, experimentos
├── eval/                # Evaluación del RAG y pruebas de seguridad
├── models/              # Registro de modelos (los pesos van fuera del repo)
├── notebooks/           # EDA y entrenamiento en Colab
├── rag_agent/           # Agente: seguridad, recuperador, herramientas, LLM
├── src/project/         # Configuración, clases, datos, ajuste fino, evaluación
├── tests/               # Pruebas que corre la CI
├── vision_models/       # Inferencia YOLOv8 y registro de pesos
└── .github/             # CI, plantillas de PR por checkpoint e issues
```
