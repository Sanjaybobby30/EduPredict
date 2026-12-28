"""Inference needs only the model parameters, never the training rows."""
import json
from pathlib import Path

MODEL = json.loads((Path(__file__).parent/"docs"/"model.json").read_text(encoding="utf-8"))
SPECS = [("Study hours per week", 1, 44, 16), ("Attendance (%)", 60, 100, 69),
         ("Previous exam score", 50, 100, 61)]


def score(values):
    if len(values) != len(SPECS) or not all(lo <= v <= hi for v, (_,lo,hi,_) in zip(values, SPECS)):
        raise ValueError("Choose values within the displayed ranges.")
    return MODEL["intercept"] + sum(w * v for w, v in zip(MODEL["weights"], values, strict=True))
