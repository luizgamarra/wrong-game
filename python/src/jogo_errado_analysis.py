from __future__ import annotations

import csv
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from jogo_errado_model import (
    BoundedOptionalityParams,
    effective_local_gap,
    infinite_horizon_value_exploit,
    infinite_horizon_value_preserve,
    lambda_star,
    structural_optionality_premium,
    structural_value_gap,
    theorem_1_condition_holds,
    theorem_1_margin,
)


OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"
MODEL_VERSION = "wrong-game-core-exit-cost-v1"


def frange(start: float, stop: float, step: float) -> Iterable[float]:
    value = start
    while value <= stop + 1e-12:
        yield round(value, 10)
        value += step


def classify_regime(params: BoundedOptionalityParams) -> str:
    premium = structural_optionality_premium(params)
    if premium <= 0:
        return "no-structural-premium"
    if theorem_1_condition_holds(params):
        return "wrong-game"
    return "local-gain-dominates"


def sweep_parameter_grid() -> list[dict[str, float | str]]:
    rows: list[dict[str, float | str]] = []
    for optionality_weight in frange(0.5, 5.0, 0.25):
        for exploit_factor in frange(0.2, 0.95, 0.05):
            params = BoundedOptionalityParams(
                optionality_weight=optionality_weight,
                exploit_factor=exploit_factor,
            )
            premium = structural_optionality_premium(params)
            row = {
                "optionality_weight": optionality_weight,
                "exploit_factor": exploit_factor,
                "premium": premium,
                "effective_gap": effective_local_gap(params),
                "margin": theorem_1_margin(params),
                "lambda_star": lambda_star(params) if premium > 0 else "",
                "value_exploit": infinite_horizon_value_exploit(params),
                "value_preserve": infinite_horizon_value_preserve(params),
                "delta_j": structural_value_gap(params),
                "regime": classify_regime(params),
            }
            rows.append(row)
    return rows


def phase_slices_by_weight(
    rows: list[dict[str, float | str]],
) -> list[dict[str, float | str]]:
    weights = sorted({float(r["optionality_weight"]) for r in rows})
    slices: list[dict[str, float | str]] = []
    for weight in weights:
        subset = sorted(
            (r for r in rows if float(r["optionality_weight"]) == weight),
            key=lambda r: float(r["exploit_factor"]),
        )
        wrong = [r for r in subset if r["regime"] == "wrong-game"]
        slices.append(
            {
                "optionality_weight": weight,
                "wrong_count": len(wrong),
                "min_kE_wrong": wrong[0]["exploit_factor"] if wrong else "",
                "max_kE_wrong": wrong[-1]["exploit_factor"] if wrong else "",
            }
        )
    return slices


def phase_slices_by_factor(
    rows: list[dict[str, float | str]],
) -> list[dict[str, float | str]]:
    factors = sorted({float(r["exploit_factor"]) for r in rows})
    slices: list[dict[str, float | str]] = []
    for factor in factors:
        subset = sorted(
            (r for r in rows if float(r["exploit_factor"]) == factor),
            key=lambda r: float(r["optionality_weight"]),
        )
        wrong = [r for r in subset if r["regime"] == "wrong-game"]
        slices.append(
            {
                "exploit_factor": factor,
                "wrong_count": len(wrong),
                "first_weight_wrong": wrong[0]["optionality_weight"] if wrong else "",
                "last_weight_wrong": wrong[-1]["optionality_weight"] if wrong else "",
            }
        )
    return slices


def write_csv(rows: list[dict[str, float | str]], path: Path) -> None:
    if not rows:
        raise ValueError("rows must not be empty")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_markdown_summary(rows: list[dict[str, float | str]], path: Path) -> None:
    wrong = [r for r in rows if r["regime"] == "wrong-game"]
    safe = [r for r in rows if r["regime"] == "local-gain-dominates"]
    ambiguous = [r for r in rows if r["regime"] == "no-structural-premium"]

    weights = sorted({float(r["optionality_weight"]) for r in rows})
    exploit_factors = sorted({float(r["exploit_factor"]) for r in rows})

    by_weight: dict[float, list[dict[str, float | str]]] = {w: [] for w in weights}
    by_factor: dict[float, list[dict[str, float | str]]] = {
        k: [] for k in exploit_factors
    }
    for row in rows:
        by_weight[float(row["optionality_weight"])].append(row)
        by_factor[float(row["exploit_factor"])].append(row)

    weight_threshold_lines: list[str] = []
    for w in weights:
        subset = sorted(by_weight[w], key=lambda r: float(r["exploit_factor"]))
        wrong_subset = [r for r in subset if r["regime"] == "wrong-game"]
        if wrong_subset:
            weight_threshold_lines.append(
                f"- for `w={w:.2f}`, the `wrong-game` regime appears from `kE={float(wrong_subset[0]['exploit_factor']):.2f}` to `kE={float(wrong_subset[-1]['exploit_factor']):.2f}`"
            )
        else:
            weight_threshold_lines.append(
                f"- for `w={w:.2f}`, no grid point entered the `wrong-game` regime"
            )

    factor_threshold_lines: list[str] = []
    for k in exploit_factors:
        subset = sorted(by_factor[k], key=lambda r: float(r["optionality_weight"]))
        wrong_subset = [r for r in subset if r["regime"] == "wrong-game"]
        if wrong_subset:
            factor_threshold_lines.append(
                f"- for `kE={k:.2f}`, the first weight that makes the game wrong is `w={float(wrong_subset[0]['optionality_weight']):.2f}`"
            )
        else:
            factor_threshold_lines.append(
                f"- for `kE={k:.2f}`, no scanned weight was sufficient to enter `wrong-game`"
            )

    lines = [
        "# Regime Report",
        "",
        f"- total points: {len(rows)}",
        f"- regime `wrong-game`: {len(wrong)}",
        f"- regime `local-gain-dominates`: {len(safe)}",
        f"- regime `no-structural-premium`: {len(ambiguous)}",
        "",
        "## Formal meaning of the axes",
        "",
        "- `x` axis (`exploit_factor` or `kE`): measures how much optionality survives when the locally optimal policy `exploit` is repeated. The smaller `kE`, the more aggressive the structural erosion; the larger `kE`, the less optionality is lost per round.",
        "- `y` axis (`optionality_weight` or `w`): measures the weight of optionality in the structural functional. The larger `w`, the stronger the penalty imposed on trajectories that compress future space.",
        "",
        "## Quick reading",
        "",
        "The main boundary appears when the structural weight of optionality becomes large enough to compensate for the local gain of `exploit`.",
        "In the current model, class change is governed by the sign of the margin from Theorem 1 with explicit exit cost:",
        "",
        "`margin = lambda (1-delta) Gamma - [Delta r + eta chi (1-delta)]`",
        "",
        "- `margin > 0`  -> `wrong-game`",
        "- `margin < 0`  -> `local-gain-dominates`",
        "",
        "## Class change by structural weight",
        "",
        *weight_threshold_lines[:6],
        "",
        "## Class change by optionality erosion",
        "",
        *factor_threshold_lines[:6],
        "",
        "## Connection to the theory",
        "",
        "- the map directly implements Proposition 6.1 of Work 01;",
        "- the visual boundary in the SVG is the discrete version of the condition `Delta r + eta chi (1-delta) < lambda (1-delta) Gamma`;",
        "- the absence of points in `no-structural-premium` indicates that, on the current grid, `Gamma > 0` for all simulated cases;",
        "- the map does not prove universality of the concept, but it shows that the class `wrong-game` occupies a robust region rather than an isolated point;",
        "- because `chi` is fixed on the grid, the diagram should be read as a two-dimensional slice of a larger parametric space.",
        "",
        "## Examples",
        "",
    ]

    examples = wrong[:3] + safe[:3]
    for row in examples:
        lines.append(
            f"- `w={row['optionality_weight']}`, `kE={row['exploit_factor']}` -> `{row['regime']}`"
        )

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_metadata(rows: list[dict[str, float | str]], path: Path) -> None:
    sample = BoundedOptionalityParams()
    wrong = [r for r in rows if r["regime"] == "wrong-game"]
    safe = [r for r in rows if r["regime"] == "local-gain-dominates"]
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

    lines = [
        "# Simulation Metadata",
        "",
        f"- generated_at_utc: `{timestamp}`",
        f"- model_version: `{MODEL_VERSION}`",
        f"- total_points: `{len(rows)}`",
        f"- wrong_game_points: `{len(wrong)}`",
        f"- local_gain_points: `{len(safe)}`",
        "",
        "## Grid range",
        "",
        "- `optionality_weight`: `0.50` to `5.00`, step `0.25`",
        "- `exploit_factor`: `0.20` to `0.95`, step `0.05`",
        "",
        "## Fixed parameters",
        "",
    ]

    for key, value in asdict(sample).items():
        if key in {"optionality_weight", "exploit_factor"}:
            continue
        lines.append(f"- `{key}`: `{value}`")

    lines.extend(
        [
            "",
            "## Classification rule",
            "",
            "- `premium = Sum_P - Sum_E`",
            "- `effective_gap = Delta r + eta chi (1-delta)`",
            "- `margin = lambda (1-delta) premium - effective_gap`",
            "- `wrong-game` when `premium > 0` and `margin > 0`",
        ]
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_output_readme(path: Path) -> None:
    lines = [
        "# Python Layer Output",
        "",
        "This directory contains the artifacts generated automatically by `src/jogo_errado_analysis.py`.",
        "",
        "## Files",
        "",
        "- `phase_diagram.csv`: full grid with metrics and pointwise classification.",
        "- `phase_diagram.svg`: discrete heatmap of the regime boundary in the `(w, kE)` plane.",
        "- `regime_report.md`: synthetic textual reading of the grid.",
        "- `phase_slices_by_weight.csv`: grid slices by structural weight, with the interval of `kE` that enters `wrong-game`.",
        "- `phase_slices_by_factor.csv`: grid slices by optionality erosion, with the first `w` that makes the game wrong.",
        "- `metadata.md`: model version, timestamp, fixed parameters, and classification rule.",
        "",
        "## Correct use",
        "",
        "- these files demonstrate internal coherence of the model and the geometry of the boundary;",
        "- they do not amount to external empirical validation;",
        "- the denser analytical report of the work is in `../simulation-report.md`.",
        "",
        "## Regeneration",
        "",
        "```powershell",
        "python 03-english/01-wrong-game/python/src/jogo_errado_analysis.py",
        "```",
        "",
        "## Stability note",
        "",
        "- artifact names such as `.csv` and `.svg` are kept stable on purpose for operational continuity and easier future publication workflows.",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_svg_heatmap(rows: list[dict[str, float | str]], path: Path) -> None:
    weights = sorted({float(r["optionality_weight"]) for r in rows})
    exploit_factors = sorted({float(r["exploit_factor"]) for r in rows})

    cell = 24
    left = 80
    top = 60
    width = left + len(exploit_factors) * cell + 40
    height = top + len(weights) * cell + 60

    def color_for(regime: str) -> str:
        if regime == "wrong-game":
            return "#c0392b"
        if regime == "local-gain-dominates":
            return "#1f7a4c"
        return "#7f8c8d"

    by_key = {
        (float(r["optionality_weight"]), float(r["exploit_factor"])): str(r["regime"])
        for r in rows
    }

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<style>text { font-family: Arial, sans-serif; font-size: 10px; fill: #111; }</style>',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="20" y="24" font-size="16">Regime map for the wrong-game concept</text>',
        '<text x="20" y="40">x-axis: exploit_factor | y-axis: optionality_weight</text>',
    ]

    for xi, factor in enumerate(exploit_factors):
        x = left + xi * cell
        parts.append(f'<text x="{x + 2}" y="{top - 10}">{factor:.2f}</text>')

    for yi, weight in enumerate(weights):
        y = top + yi * cell
        parts.append(f'<text x="15" y="{y + 16}">{weight:.2f}</text>')
        for xi, factor in enumerate(exploit_factors):
            x = left + xi * cell
            regime = by_key[(weight, factor)]
            color = color_for(regime)
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell-1}" height="{cell-1}" fill="{color}" stroke="#ffffff" stroke-width="1"/>'
            )

    legend_y = top + len(weights) * cell + 25
    legend = [
        ("#c0392b", "wrong-game"),
        ("#1f7a4c", "local-gain-dominates"),
        ("#7f8c8d", "no-structural-premium"),
    ]
    legend_x = 20
    for color, label in legend:
        parts.append(
            f'<rect x="{legend_x}" y="{legend_y}" width="12" height="12" fill="{color}"/>'
        )
        parts.append(f'<text x="{legend_x + 18}" y="{legend_y + 10}">{label}</text>')
        legend_x += 140

    parts.append("</svg>")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def generate_outputs() -> dict[str, Path]:
    rows = sweep_parameter_grid()
    csv_path = OUTPUT_DIR / "phase_diagram.csv"
    md_path = OUTPUT_DIR / "regime_report.md"
    svg_path = OUTPUT_DIR / "phase_diagram.svg"
    weight_slice_path = OUTPUT_DIR / "phase_slices_by_weight.csv"
    factor_slice_path = OUTPUT_DIR / "phase_slices_by_factor.csv"
    metadata_path = OUTPUT_DIR / "metadata.md"
    readme_path = OUTPUT_DIR / "README.md"

    write_csv(rows, csv_path)
    write_markdown_summary(rows, md_path)
    write_svg_heatmap(rows, svg_path)
    write_csv(phase_slices_by_weight(rows), weight_slice_path)
    write_csv(phase_slices_by_factor(rows), factor_slice_path)
    write_metadata(rows, metadata_path)
    write_output_readme(readme_path)

    return {
        "csv": csv_path,
        "markdown": md_path,
        "svg": svg_path,
        "weight_slices": weight_slice_path,
        "factor_slices": factor_slice_path,
        "metadata": metadata_path,
        "readme": readme_path,
    }


if __name__ == "__main__":
    outputs = generate_outputs()
    for key, value in outputs.items():
        print(f"{key}: {value}")
