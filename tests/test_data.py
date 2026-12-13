from pathlib import Path

from project.classes import CLASSES, map_category
from project.data import assign_split, check_no_leakage, grouped_split
from project.evaluation import f1_score, iou


def _fake_paths(root: Path):
    return [root / "seaclear" / f"dive_{g:02d}" / f"img_{i}.jpg" for g in range(40) for i in range(5)]


def test_grouped_split_has_no_leakage():
    root = Path("/data/raw")
    splits = grouped_split(_fake_paths(root), root)
    assert sum(len(v) for v in splits.values()) == 200
    assert check_no_leakage(splits, root)


def test_split_is_reproducible():
    assert assign_split("taco/batch_1") == assign_split("taco/batch_1")


def test_category_mapping():
    assert map_category("Clear plastic bottle") == "botella_plastico"
    assert map_category("Fishing net") == "red_cabo_pesca"
    assert map_category("Plastic film") == "bolsa_plastico"
    assert map_category("Unknown thing") == "otro_residuo"
    assert len(set(CLASSES)) == len(CLASSES)


def test_metrics():
    assert iou([0, 0, 10, 10], [0, 0, 10, 10]) == 1.0
    assert iou([0, 0, 10, 10], [20, 20, 30, 30]) == 0.0
    assert abs(f1_score(0.5, 0.5) - 0.5) < 1e-9
