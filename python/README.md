# Python Layer

This directory contains the executable and reproducible computational layer for the English export of Work 01.

## Structure

- `src/jogo_errado_model.py`: canonical bounded-optionality model, structural-value formulas, and the capture mechanism.
- `src/jogo_errado_analysis.py`: parameter sweep, regime classification, SVG generation, and metadata export.
- `tests/`: regression and monotonicity tests for the canonical model.
- `output/`: generated artifacts intended for reading, citation support, and publication packaging.

## Scope

The Python layer does not replace the formal theory. It serves four purposes:

1. verify the algebra numerically;
2. audit the regime boundary;
3. provide reproducible appendices;
4. keep the public-facing package consistent with the canonical core.

## Run

```powershell
python 03-english/01-wrong-game/python/src/jogo_errado_analysis.py
pytest 03-english/01-wrong-game/python/tests -q
```

## Naming note

Module names remain in Portuguese for stability. At this stage we preserve operational continuity and avoid unnecessary API churn while translating the surrounding public-facing documentation into English.
