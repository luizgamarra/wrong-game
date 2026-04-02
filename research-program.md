# Research Program

This document organizes Work 01 as a high-scope research program. The goal is not merely to have a strong chapter; it is to build a theory capable of speaking to applied mathematics, decision theory, adaptive systems, economics, coordination, and strategic philosophy.

## 1. Central question

Under what conditions does a rational system maximize local performance while still destroying the structural value of its own trajectory?

## 2. Minimum core already established

- definition of relative wrong game;
- structural value with infinite horizon;
- bounded-optionality model on `[0,1]`;
- sufficient condition for a wrong-game regime;
- critical threshold `lambda_*`;
- monotonicity in `lambda` and monotone effect of explicit exit cost;
- basic invariances of the core under positive rescaling;
- reward-based capture mechanism;
- monotonicity of expected duration in the bad game under a local-competence proxy.

## 3. Scope of theoretical expansion

### Line A - General theory of regime change

Objective:

- move beyond the two-policy example;
- model menus of games and transitions between regimes;
- treat game selection as part of rationality.

### Line B - Phase boundaries

Objective:

- map regions of parameter space in which the game is structurally wrong;
- study how those regions move with `lambda`, `delta`, exit cost, and reinforcement sensitivity.

### Line C - Theory of capture

Objective:

- include identity, sunk cost, reputation, and coordination as lock-in variables;
- formalize the difference between chosen permanence and induced permanence.

### Line D - Partial universality

Objective:

- identify families of games that are wrong on whole regions of state space;
- separate contingent properties from structural ones.

## 4. Computational scope

### Short term

- Python parametric sweeps are already implemented;
- regime maps in CSV and SVG are already generated;
- parametric slices and auditable metadata are already available;
- replicable appendices already exist for the canonical core.

### Medium term

- notebooks and richer plots;
- simulations with multiple games;
- comparisons among agents with different learning mechanisms.

### Long term

- calibration studies with real cases;
- a library of structural examples;
- an eventual bridge to reinforcement learning and regime-switching MDPs.

## 5. Criterion for "Nobel-level scope"

For this work to deserve genuinely high ambition, it must achieve at least part of the following:

1. explain a broad and recurring pattern with a simple mathematical structure;
2. show that the pattern is not just metaphor, but a formal class of phenomena;
3. generate testable predictions;
4. connect different domains under the same causal form;
5. open a research program rather than merely a strong essay.

## 6. Next concrete milestones

1. Prove results beyond the minimal model.
2. Move from bidimensional phase maps to broader boundary families.
3. Connect Work 01 to Work 02 on optionality and to Work 06 on exit.
4. Organize three to five short case studies with the same structural signature.
5. Keep the canonical package explicitly separated from historical development material.
