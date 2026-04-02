# Central Thesis

An agent may be perfectly rational inside a game and still fail at the structural level, because local rationality does not choose the game; it only optimizes within it.

## Short Formulation

If the current game degrades accessible futures, then winning that game accelerates loss.

## Strong Formulation

A game is wrong when:

1. it admits a locally optimal policy;
2. it rewards initial adherence;
3. it reinforces the agent's permanence;
4. it compresses optionality, reversibility, or autonomy;
5. it yields lower structural value than an available alternative trajectory.

In that case, local victory is not an imperfect approximation of real victory. It is a causal force against real victory.

## Minimal Mathematical Formulation

Let:

- `r_t` be local payoff;
- `O_t` be future optionality;
- `L_t` be lock-in;
- `c_t` be the explicit structural cost of exit or reconfiguration;
- `U_t = r_t + lambda O_t - mu L_t - eta c_t` be instantaneous structural utility;
- `J^pi = E[sum_{t=0}^\infty delta^t U_t]` be total structural value, with `0 < delta < 1`.

We will say that a game `g` is wrong for the policy class under consideration when there exists a policy `pi_local` such that:

- `pi_local` maximizes `r_t` pointwise;
- `J^{pi_local}(x_0, g) < J^{pi_alt}(x_0, \tilde g)` for at least one feasible alternative policy `pi_alt`.

## Promise of the Book

This work aims to replace the question "how do we win?" with the more fundamental question "which game is worth winning?"

## What This Work Already Proves in the Canonical Core

- that `wrong game` can be defined without vague metaphor;
- that sufficient conditions exist under which local optimization produces structural defeat;
- that the capture mechanism can be modeled and tested;
- that the concept survives the transition from philosophical essay to computational experiment.

## What Remains Open

- generalizing the result to broader families of games and policies;
- endogenizing exit menus and regime change;
- calibrating case studies with data and empirical reconstructions;
- integrating Work 01 formally with Works 02 and 06.
