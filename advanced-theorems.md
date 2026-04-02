# Advanced Theorems, Extensions, and Conjectures

This file organizes natural extensions of the theory beyond the minimal model. The point is not to pretend that everything is already proved, but to make clear what is already a result, what is a plausible proposition, and what requires new mathematics.

## 1. Static comparisons of the bounded model

### Proposition A1 - Monotonicity in `lambda`

In the bounded model, the structural difference

`Delta J = J^P - J^E`

is increasing in `lambda` whenever `Gamma > 0`.

### Intuition

The greater the weight of the future in the value function, the greater the penalty imposed on optionality erosion.

### Status

- already proved in [formalization.md](/c:/Users/luizf/OneDrive/Documentos/Nobel/03-english/01-wrong-game/formalization.md) and [proofs.md](/c:/Users/luizf/OneDrive/Documentos/Nobel/03-english/01-wrong-game/proofs.md).

## 2. Wrong-game region in parameter space

### Definition A2 - Critical region

The critical region of the model is the set:

`R_wrong = {(delta, lambda, o_0, kappa_E, kappa_P, Delta r, chi, eta) : Delta r + eta chi (1-delta) < lambda (1-delta) Gamma}`.

### Interpretation

`R_wrong` is a conceptual phase boundary. Inside it, local gain no longer compensates structural erosion.

### Use

- sensitivity analysis;
- identification of robust and fragile regimes;
- comparison across real domains.

## 3. Local universality of the concept

### Definition A3 - Universally wrong on a region

A game `g` is universally wrong on a region `X` if, for every `x_0 in X`, every admissible locally optimal policy induces lower structural value than some viable alternative.

### Conjecture A3.1

If a game combines:

1. permanence reinforcement;
2. monotone reduction of optionality;
3. increasing exit cost;
4. absence of an endogenous reversal mechanism,

then there exists a nontrivial region `X` on which `g` is universally wrong.

### Relevance

This conjecture is much stronger than the minimal model and moves the concept toward a structural class rather than a single example.

## 4. Success-capture theorem

### Conjecture A4.1

In families of games with retrospective reinforcement, the combination of

- greater local competence,
- greater immediate reward,
- greater exit cost,

generates a dynamic in which expected time in the game grows convexly with effective competence.

### What remains to be proved

- conditions for convexity, not only monotonicity;
- explicit dependence on exit cost;
- robustness under evaluation noise.

## 5. Semantic invariance of the concept

### Proposition A5 - Invariance under affine transformation of local payoff

If we replace `r` by `r' = a r + b`, with `a > 0`, local policy ordering does not change. Therefore the concept of wrong game should not depend on the nominal scale of local payoff, but on its relation to the structural premium.

### Relevance

This helps show that the concept is not a mere artifact of measurement units.

### Status

- the local case is already proved in the formal core;
- extension to broader families of transformations still belongs to the open agenda.

## 6. Theory of classes of wrong games

### Initial taxonomy

- destructive: reduce material optionality;
- sterile: consume energy without expanding the future;
- addictive: maximize permanence reinforcement;
- capturing: increase exit cost and identity coupling;
- masked: produce excellent metric appearance while impoverishing structure.

### Conjecture A6.1

These classes may be described by distinct combinations of three derivatives:

- `dO/da`: marginal effect on optionality;
- `dL/da`: marginal effect on lock-in;
- `dp_stay/dr`: sensitivity of permanence to reward.

## 7. High-scope proof agenda

To bring the concept to a more ambitious level, the work would eventually need to produce:

1. a class of results for Markov decision processes with regime change;
2. a phase-boundary theorem for wrong-game regions;
3. a proof of monotonicity and, if possible, convexity of lock-in under reinforcement;
4. a partially continuous-time or compact-state formulation;
5. robustness results under perception noise and model error.
