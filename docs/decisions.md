# Registro de decisiones

| Fecha | Decisión | Alternativas consideradas | Motivo |
|---|---|---|---|
| 2026-12-04 | Detector YOLOv8n (Ultralytics) | YOLOv8s, RT-DETR | El artículo base usa YOLOv8; *nano* entrena rápido en una T4 de Colab |
| 2026-12-04 | LLM Qwen2.5-1.5B-Instruct | Llama 3.2 3B, API comercial | Licencia Apache-2.0, corre en CPU con Ollama, buen español |
| 2026-12-12 | Taxonomía de 8 clases (`src/project/classes.py`) | Clases originales de TACO (60) | Clases útiles para el inspector y con suficientes ejemplos por clase |
| 2026-12-12 | Partición agrupada por fuente/escena | Partición aleatoria por imagen | Evita fuga entre fotos casi idénticas de la misma escena |
| 2026-12-12 | RAG BM25 sobre el compendio normativo (24 fragmentos) | Embeddings + FAISS | Corpus pequeño; BM25 es la línea base del RAG y no requiere GPU |
| 2026-12-12 | No versionar las fotos de referencia | Subirlas a `data/` | Son fotos de medios, sin licencia de redistribución, y el repo es público |
| 2026-12-12 | Modo de respaldo con plantilla si no hay LLM | Fallar sin LLM | La demo y la CI funcionan sin servidor LLM |
