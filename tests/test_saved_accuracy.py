"""Lightweight checks that saved summary and per-model accuracy artifacts agree."""

import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = REPO_ROOT / "outputs"
SUMMARY_PATH = OUTPUTS_DIR / "summary.json"

MODEL_TASK_KEYS = (
    "rf_binary",
    "mlp_binary",
    "rf_multiclass",
    "mlp_multiclass",
)

# Allow tiny rounding differences in saved fractions without scaling by score.
ACCURACY_ABS_TOL = 1e-9


def _accuracy(path: Path, model_task: str) -> float:
    data = json.loads(path.read_text(encoding="utf-8"))
    if path == SUMMARY_PATH:
        assert model_task in data, f"Missing {model_task} in {path.name}"
        data = data[model_task]

    value = data.get("accuracy")
    assert type(value) in (int, float) and 0 <= value <= 1, (
        f"Missing or invalid accuracy for {model_task} in {path.name}: {value!r}"
    )
    return value


@pytest.mark.parametrize("model_task", MODEL_TASK_KEYS)
def test_saved_accuracy_matches_summary(model_task: str) -> None:
    metrics_path = OUTPUTS_DIR / f"{model_task}_metrics.json"
    summary_accuracy = _accuracy(SUMMARY_PATH, model_task)
    metrics_accuracy = _accuracy(metrics_path, model_task)

    assert summary_accuracy == pytest.approx(
        metrics_accuracy, rel=0, abs=ACCURACY_ABS_TOL
    ), (
        f"Saved accuracy mismatch for {model_task}: "
        f"{SUMMARY_PATH.name}={summary_accuracy!r}, "
        f"{metrics_path.name}={metrics_accuracy!r} "
        f"(abs={ACCURACY_ABS_TOL}, rel=0)"
    )
