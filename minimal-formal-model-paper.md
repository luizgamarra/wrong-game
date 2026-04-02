# A Minimal Formal Model of Wrong Games

## 1. Problem

Much of modern strategic theory studies how to win inside a given game. This work asks a prior question: when is the game itself structurally degrading, so that local optimization worsens the total trajectory?

We call this phenomenon a `wrong game`: a regime in which an agent may be rational, efficient, and successful at the local level while still impoverishing optionality, increasing lock-in, and reducing structural value.

## 2. Gap

Neighboring traditions capture parts of the problem:

- game theory models strategy inside the game;
- optimal control models trajectories and dynamic trade-offs;
- real options models optionality in economic settings;
- path dependence and lock-in model historical entrapment;
- reinforcement learning models updating by reward.

But the combination of these pieces into an explicit category of board-selection error remains rare: the failure lies not in the move, but in the game that was selected or accepted.

## 3. Definitions

Let `Gcal = {g_1, ..., g_m}` be a finite space of games. Each game `g` has actions `A(g)`, local payoff `r(x, a, g)`, and state dynamics.

Let the aggregate state be:

`x_t = (o_t, l_t, z_t)`,

where:

- `o_t` is future optionality;
- `l_t` is lock-in;
- `z_t` aggregates additional variables.

Define instantaneous structural utility:

`U(x_t, a_t, g_t) = r(x_t, a_t, g_t) + lambda o_t - mu l_t - c(x_t, a_t, g_t)`.

The structural value of a policy `pi` is:

`J^pi(x_0, g_0) = E[sum_{t=0}^\infty delta^t U(x_t, a_t, g_t)]`,

with `0 < delta < 1`.

## 4. Wrong Game Relative to Agent and Menu

A game `g` is called a `wrong game` relative to `(x_0, P, M, W)` if there exists a policy `pi_local in P` such that:

1. `pi_local` is locally optimal in `g`;
2. `pi_local` reinforces permanence in `g`;
3. `pi_local` reduces optionality or increases lock-in persistently;
4. there exists a feasible alternative `pi_alt` in some `tilde g in M` such that
   `J^{pi_local}(x_0, g) < J^{pi_alt}(x_0, tilde g)`.

This definition is relative, not absolute.

## 5. Minimal Model

Consider a game with two stationary policies:

- `exploit`: locally optimal;
- `preserve`: structurally prudent.

Assume:

- `r_exploit > r_preserve`;
- `o_t in [0,1]`;
- `o_{t+1}^{exploit} = kappa_E o_t`, with `0 <= kappa_E < 1`;
- `o_{t+1}^{preserve} = 1 - kappa_P (1-o_t)`, with `0 <= kappa_P < 1`.

In the extended model of this work, `preserve` may carry an explicit exit cost `chi >= 0` paid at the initial instant.

## 6. Main Result

Define:

- `Delta r = r_exploit - r_preserve`;
- `Gamma = Sum_P - Sum_E`, the structural optionality premium.

Then, in the bounded optionality model with initial exit cost `chi`, `exploit` is structurally worse than `preserve` if:

`Delta r + eta chi (1-delta) < lambda (1-delta) Gamma`,

assuming `Gamma > 0`.

Equivalently, there exists a threshold:

`lambda_* = [Delta r + eta chi (1-delta)] / [(1-delta) Gamma]`

such that `preserve` structurally dominates `exploit` for every `lambda > lambda_*`.

## 7. Proofs

Formal proofs are developed in [proofs.md](/c:/Users/luizf/OneDrive/Documentos/Nobel/03-english/01-wrong-game/proofs.md). The core argument is simple:

1. `exploit` preserves less future optionality;
2. `preserve` rebuilds more optionality, but may pay an initial exit cost;
3. the comparison between the two is governed by a closed inequality;
4. the resulting frontier is explicit in parameter space.

## 8. Computational Layer

The model is implemented in Python and generates:

- `phase_diagram.csv`
- `phase_diagram.svg`
- `regime_report.md`
- `phase_slices_by_weight.csv`
- `phase_slices_by_factor.csv`
- `metadata.md`

These artifacts show that the concept does not arise as an isolated corner case: the class `wrong-game` occupies a robust region of the simulated grid.

## 9. What This Paper Demonstrates

- a minimal formal definition of the concept;
- a non-trivial sufficient condition;
- an explicit structural threshold;
- a computational frontier consistent with the theory.

## 10. What This Paper Does Not Demonstrate

- universality of the concept in general processes;
- complete characterization of game menus;
- empirical robustness in real-world cases;
- general convexity of capture by competence;
- a full theory of dynamic exit costs.

## 11. Correct Reading of the Contribution

This text should be read as a `minimal formal model`, not as a completed general theory. Its value lies in showing that the thesis "winning the wrong game" can already be treated as a formal object with an analytic result and a regime geometry, rather than as a purely philosophical metaphor.
