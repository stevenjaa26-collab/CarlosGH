"""Evaluación de la línea base y del modelo ajustado (CP2/CP3).

Ambos modelos se evalúan con el mismo ``data.yaml`` y la misma partición de
prueba, para que la comparación sea justa.
"""
from . import config


def evaluate_detector(weights: str, data_yaml: str, split: str = "test", imgsz: int = 640) -> dict:
    """Evalúa un detector YOLOv8 y devuelve las métricas principales.

    Parameters
    ----------
    weights : str
        Ruta o nombre de los pesos (p. ej., ``"yolov8n.pt"`` para la línea base COCO).
    data_yaml : str
        Archivo ``data.yaml`` generado por :mod:`project.data`.
    split : {'val', 'test'}, optional
        Partición a evaluar.
    imgsz : int, optional
        Tamaño de imagen.

    Returns
    -------
    dict
        ``precision``, ``recall``, ``map50`` y ``map50_95`` (promedios por clase).
    """
    from ultralytics import YOLO  # import diferido: las pruebas no necesitan ultralytics

    metrics = YOLO(weights).val(data=data_yaml, split=split, imgsz=imgsz, seed=config.SEED)
    box = metrics.box
    return {"precision": float(box.mp), "recall": float(box.mr),
            "map50": float(box.map50), "map50_95": float(box.map)}


def f1_score(precision: float, recall: float) -> float:
    """Calcula el F1 a partir de precisión y exhaustividad.

    Parameters
    ----------
    precision, recall : float
        Valores entre 0 y 1.

    Returns
    -------
    float
        Media armónica; 0 si ambos son 0.
    """
    return 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)


def iou(box_a, box_b) -> float:
    """Intersección sobre unión de dos cajas ``(x1, y1, x2, y2)``.

    Parameters
    ----------
    box_a, box_b : sequence of float
        Cajas en coordenadas absolutas.

    Returns
    -------
    float
        Valor entre 0 y 1.
    """
    x1, y1 = max(box_a[0], box_b[0]), max(box_a[1], box_b[1])
    x2, y2 = min(box_a[2], box_b[2]), min(box_a[3], box_b[3])
    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)
    area_a = (box_a[2] - box_a[0]) * (box_a[3] - box_a[1])
    area_b = (box_b[2] - box_b[0]) * (box_b[3] - box_b[1])
    union = area_a + area_b - inter
    return inter / union if union > 0 else 0.0
