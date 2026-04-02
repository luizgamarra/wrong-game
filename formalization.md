# Formalization

## 1. Formal setup

Let `Gcal = {g_1, ..., g_m}` be a finite space of possible games. Each game `g` is described by:

- action set `A(g)`;
- local payoff `r(x, a, g)`;
- state dynamics `F(x, a, g)`;
- permanence or game-change dynamics `Phi(x, a, g)`.

The aggregate state of the agent at time `t` is:

`x_t = (o_t, l_t, z_t)`,

where:

- `o_t in [0,1]` is normalized future optionality;
- `l_t in [0,1]` is normalized lock-in;
- `z_t` aggregates the remaining system variables.

## 2. Local victory and structural victory

### Definition 2.1 - Locally optimal policy

A policy `pi_local` is locally optimal in `g_t` if, for each state `x_t`,

`pi_local(x_t, g_t) in argmax_{a in A(g_t)} r(x_t, a, g_t)`.

### Definition 2.2 - Instantaneous structural utility

Define:

`U(x_t, a_t, g_t) = r(x_t, a_t, g_t) + lambda o_t - mu l_t - c(x_t, a_t, g_t)`,

with `lambda > 0`, `mu > 0`, and `U` uniformly bounded.

### Definition 2.3 - Structural value

For a policy `pi`,

`J^pi(x_0, g_0) = E[sum_{t=0}^\infty delta^t U(x_t, a_t, g_t)]`,

with `0 < delta < 1`.

The infinite-horizon choice is deliberate: the theory of wrong games compares structural trajectories, not arbitrary finite episodes.

## 3. Formal definition of wrong game

### Definition 3.1 - Relative wrong game

We say that a game `g` is wrong relative to the quadruple `(x_0, P, M, W)`, where:

- `x_0` is the initial state;
- `P` is the class of policies available to the agent;
- `M subseteq Gcal` is the menu of accessible games;
- `W` is the adopted structural value function,

if there exists a policy `pi_local in P` such that:

1. `pi_local` is locally optimal in `g`;
2. `pi_local` reinforces permanence in `g`;
3. `pi_local` reduces optionality or increases lock-in persistently;
4. there exists `tilde g in M` and a feasible policy `pi_alt in P` such that
   `J^{pi_local}(x_0, g) < J^{pi_alt}(x_0, tilde g)`.

This definition is relative, not absolute. A wrong game is not a pure property of the board; it is a property of the board in relation to the agent, the entry state, and the actually available exits.

### Observation

If we want a stronger notion, we may call `g` universally wrong on a region `X` if the inequality above holds for every `x_0 in X` and every admissible locally optimal policy.

## 4. Minimal model with bounded optionality

Consider a game `g_bad` with two actions:

- `exploit`: locally optimal in immediate payoff;
- `preserve`: structurally prudent.

Assume:

- `r_exploit > r_preserve`;
- `o_t in [0,1]`;
- `o_{t+1}^{exploit} = kappa_E o_t`, with `0 <= kappa_E < 1`;
- `o_{t+1}^{preserve} = 1 - kappa_P (1 - o_t)`, with `0 <= kappa_P < 1`;
- `exploit` pays no explicit exit cost;
- `preserve` pays a one-shot reconfiguration cost `chi >= 0` at the initial instant;
- `U_t = r_t + lambda o_t - eta c_t`, where `c_0 = chi` under `preserve` and `c_t = 0` otherwise.

Interpretation:

- `exploit` contracts optionality toward `0`;
- `preserve` rebuilds optionality toward `1`;
- `preserve` may be structurally better while still requiring an explicit exit cost;
- the state remains physically bounded, avoiding artifacts of unbounded linear growth.

## 5. Discounted optionality sum

In the model above:

- `o_t^E = o_0 kappa_E^t`;
- `o_t^P = 1 - (1-o_0) kappa_P^t`.

Hence:

- `Sum_E = sum_{t=0}^\infty delta^t o_t^E = o_0 / (1 - delta kappa_E)`;
- `Sum_P = sum_{t=0}^\infty delta^t o_t^P = 1/(1-delta) - (1-o_0)/(1 - delta kappa_P)`.

Define the structural optionality premium:

`Gamma(o_0, delta, kappa_E, kappa_P) = Sum_P - Sum_E`.

## 6. Central proposition of the bounded model

### Proposition 6.1 - Sufficient condition for a wrong game

In the bounded model above, `exploit` is locally optimal but structurally worse than `preserve` if:

`Delta r + eta chi (1-delta) < lambda (1-delta) Gamma(o_0, delta, kappa_E, kappa_P)`,

where `Delta r = r_exploit - r_preserve`,

provided that `Gamma(o_0, delta, kappa_E, kappa_P) > 0`.

This condition shows that, under bounded optionality, the thesis remains valid without relying on states that grow to `+infty` or collapse to `-infty`, and it still supports explicit exit cost.

### Proposition 6.2 - Critical threshold for structural weight

If `Gamma > 0`, there exists a threshold

`lambda_* = [Delta r + eta chi (1-delta)] / [(1-delta) Gamma]`,

such that:

- if `lambda > lambda_*`, then `preserve` structurally dominates `exploit`;
- if `lambda < lambda_*`, local gain may still dominate total evaluation.

This translates the thesis into boundary language: it is not enough to say that optionality matters; one must know how much weight it carries in the value function.

### Proposition 6.3 - Monotonicity in `lambda`

Define `Delta J(lambda) = J^preserve - J^exploit` in the bounded model with `Gamma > 0`. Then:

`d Delta J / d lambda = Gamma > 0`.

Therefore the structural superiority of `preserve` grows monotonically with the weight of optionality.

### Proposition 6.4 - Effect of exit cost

In the same model, `Delta J` is strictly decreasing in `chi` whenever `eta > 0`.

In other words: explicit exit cost does not destroy the concept of wrong game, but it shifts the critical boundary against the structurally prudent policy.

### Proposition 6.5 - Invariance of local ordering under positive affine transformation

If we replace local payoff by

`r'(x,a,g) = a r(x,a,g) + b`,

with `a > 0`, then the set of locally optimal actions in each state is unchanged.

Hence the notion of locally optimal policy is invariant to the nominal scale of payoff.

### Proposition 6.6 - Invariance of structural ordering under positive rescaling of the functional

If we replace the structural functional by

`U'_t = a U_t + b`,

with `a > 0`, then

`J'^pi = a J^pi + b/(1-delta)`.

Therefore the structural ordering between policies is preserved.

This proposition guarantees that the conceptual classification does not depend on mere unit changes, provided that the transformation is applied to the complete functional.

## 7. Reward-based capture mechanism

Let `p_stay(r)` be the probability of staying in the same game after a local victory with observed reward `r`. Assume:

`p_stay(r) = sigma(alpha + beta r + gamma e)`,

where:

- `sigma` is the logistic function;
- `beta > 0`;
- `e` is perceived exit cost.

### Proposition 7.1 - Victory increases permanence

Under `beta > 0`, we have:

`dp_stay / dr = beta sigma(z)(1 - sigma(z)) > 0`.

Therefore local victories increase the probability of staying in the game.

### Observation

This proposition does not claim that every form of permanence is pathological. It claims only that, if reward reinforces permanence, then local success itself can make exit harder.

## 8. Local competence as a narrow proxy

Let `q in [0,1]` be a proxy for local competence, defined as the probability that the agent finds the action with highest immediate payoff inside the bad game.

### Proposition 8.1 - Under reward-reinforcement capture, local competence increases expected entrapment

If:

1. expected reward grows with `q`;
2. `p_stay` grows with reward;
3. permanence in the bad game is geometric with parameter `1-p_stay`,

then the expected duration in the bad game,

`E[tau_bad | q] = 1 / (1 - p_stay(q))`,

is increasing in `q`.

This result should be read as a conditional proposition about a specific reinforcement mechanism, not as a universal theorem about every notion of intelligence.

## 9. Corollaries

### Corollary 9.1

A clean local metric is not enough to validate the game in which it is embedded.

### Corollary 9.2

The correct structural question is not "what is the best move?" but "what does this sequence of victories do to the space of futures?"

### Corollary 9.3

Once optionality and exit are made explicit in the value functional, game selection becomes part of rationality rather than an invisible pre-rational stage.
