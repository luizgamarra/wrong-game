# Python Layer Output

This directory contains the artifacts generated automatically by `src/jogo_errado_analysis.py`.

## Files

- `phase_diagram.csv`: full grid with metrics and pointwise classification.
- `phase_diagram.svg`: discrete heatmap of the regime boundary in the `(w, kE)` plane.
- `regime_report.md`: synthetic textual reading of the grid.
- `phase_slices_by_weight.csv`: grid slices by structural weight, with the interval of `kE` that enters `wrong-game`.
- `phase_slices_by_factor.csv`: grid slices by optionality erosion, with the first `w` that makes the game wrong.
- `metadata.md`: model version, timestamp, fixed parameters, and classification rule.

## Correct use

- these files demonstrate internal coherence of the model and the geometry of the boundary;
- they do not amount to external empirical validation;
- the denser analytical report of the work is in `../simulation-report.md`.

## Regeneration

```powershell
python 03-english/01-wrong-game/python/src/jogo_errado_analysis.py
```

## Stability note

- artifact names such as `.csv` and `.svg` are kept stable on purpose for operational continuity and easier future publication workflows.
