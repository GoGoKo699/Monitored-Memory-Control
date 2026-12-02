# Store a qutrit with one midpoint swap

A memory should return an unknown quantum state and preserve any entanglement it had with other systems. A photon detector can say which decay occurred during storage. The decoder uses that record along with the carrier. We will calculate the number of logical qubits per original memory use that an encoder and decoder can recover reliably over many independent uses. [Physical model](../science/model.md)

## Follow the branches

Take a finite-level carrier with a fixed Markovian bath. All jumps are perfectly monitored and resolve rank-one jump operators. Write $`\Gamma=\sum_\ell L_\ell^\dagger L_\ell`$ for the loss operator. In the absence of a drive or a click, the carrier evolves through $`e^{-t\Gamma/2}`$. The factor of one-half is in the amplitude update, so an eigenstate of $`\Gamma`$ with rate $`\gamma`$ survives for time $`t`$ with probability $`e^{-t\gamma}`$. Controls act on the carrier alone during the hold. Block encoders and decoders act before and after storage. [Physical model](../science/model.md)

For any schedule, let $`K`$ be the complete no-click operator. For an input density matrix $`\rho`$, the no-click probability and conditional output are

```math
p_0=\mathrm{Tr}(K\rho K^\dagger),
\qquad
\sigma=\frac{K\rho K^\dagger}{p_0}.
```

A resolved rank-one jump acts as $`|u\rangle\langle v|`$. It puts the carrier on a known ray $`u`$ while the input determines the weight of that event through $`v`$. The first click therefore separates the carrier from a purifying reference. Keeping the classical event preserves the record of this measurement. Discarding the label can hide what the reference experienced. [Capacity proof](../science/capacity.md)

In a fine record, the coherent-information contribution of a click is zero. The contribution of no click is $`p_0 S(\sigma)`$, where $`S`$ measures von Neumann entropy. The probability factor counts every original use. For multiple independent cells, conditioning on the record and using subadditivity bounds the coherent information by the sum of the individual cells' terms. A finite record and the quantum coding theorem approach the bound, so optimizing this expression over inputs gives the capacity of a fixed schedule. [Capacity proof](../science/capacity.md)

## Turn the rate into one equation

Let $`s_i`$ be the singular values of $`K`$ and $`x_i=-\ln s_i^2`$ their log attenuations. Set $`W=(KK^\dagger)^{-1}`$, whose eigenvalues are $`e^{x_i}`$. Inverting the no-click update gives $`p_0=1/\mathrm{Tr}(W\sigma)`$. This lets us choose the conditional state $`\sigma`$ and optimize entropy per mean inverse survival.

Choose $`C\gt 0`$ so that $`\tau=e^{-CW}`$ has trace one. Relative entropy gives $`S(\sigma)\le C\mathrm{Tr}(W\sigma)`$ when logs are natural. Equality holds for $`\sigma=\tau`$. Thus solve

```math
\sum_i \exp[-C e^{x_i}]=1,
\qquad Q=\frac{C}{\ln 2}.
```

The left side drops from the number of levels to zero as $`C`$ increases, so bisection suffices. The capacity $`Q`$ counts qubits per original use. If the filter is diagonal after a terminal frame change, the maximizing conditional output has weights $`q_i=\exp[-C e^{x_i}]`$. The corresponding input has populations $`\rho_{ii}=p_0 e^{x_i}q_i`$, since attenuation multiplies its population on level $`i`$ by $`e^{-x_i}`$. [Capacity proof](../science/capacity.md)

## Work a qutrit from start to finish

Use storage time $`T\gt 0`$ and jumps $`T^{-1/2}|0\rangle\langle1|`$ and $`(2/T)^{1/2}|0\rangle\langle2|`$. A click distinguishes which excited level emitted to level $`0`$. The integrated rates for levels $`0,1,2`$ are $`a=(0,1,2)`$.

If we leave the memory idle, the no-click squared singular values are $`1,e^{-1},e^{-2}`$. For the midpoint swap, exchange levels $`0`$ and $`1`$ at time $`T/2`$. Each of those two input labels then spends half the time with zero decay and half at rate $`1/T`$. Level $`2`$ spends the full interval at rate $`2/T`$. The output can be relabeled at the decoder. The log attenuations are now $`x=(1/2,1/2,2)`$ and the root equation becomes

```math
2\exp[-C e^{1/2}]+\exp[-C e^2]=1.
```

Its solution is $`C\approx 0.443711`$ nats. The conditional output populations are about $`(0.48116,0.48116,0.03768)`$ and the associated input populations are $`(0.42536,0.42536,0.14929)`$. This input has no-click probability $`0.53619`$. The no-click state has entropy $`1.19387`$ bits, giving $`0.64014`$ qubits per original use.

| Schedule | No-click probability | No-click entropy in bits | Capacity in qubits per use |
|---|---:|---:|---:|
| Idle | 0.55717 | 1.11762 | 0.62271 |
| Swap levels 0 and 1 | 0.53619 | 1.19387 | 0.64014 |
| Equal time at all three rates | 0.36788 | 1.58496 | 0.58308 |

Each row uses its own optimal input. The two-level swap raises the conditional entropy enough to offset the lower survival at those inputs. Equalizing all three losses makes the conditional state maximally mixed at the optimum and lowers survival further. [Worked examples](../science/examples.md)

For this qutrit the full time record can be compressed to a finite one. Given the jump label and the half in which it occurred, the decoder can compute which pre-swap basis label led to the click. For an arbitrary input the click labeled by initial level $`i`$ has probability $`(1-e^{-x_i})\rho_{ii}`$. Keep the no-click output and record the initial label on every click. The no-click and click probabilities sum to one. [Implementation](../science/implementation.md)

## Why one midpoint swap can be enough

Sort the integrated loss rates $`a_i=T\gamma_i`$ from smallest to largest. Unitary controls preserve norms instantaneously. During damped evolution, the least possible sum of $`k`$ losses is bounded by the $`k`$ smallest entries of $`a`$, as seen by following the largest $`k`$-dimensional volume. The determinant fixes the total loss. These bounds say $`x`$ lies in the convex hull of the permutations of $`a`$. Time-sharing the basis assignments realizes this entire set. [Control proof](../science/control.md)

At the best root $`C`$, maximize the sum of $`g_C(x_i)=\exp[-C e^{x_i}]`$ over that convex hull. On a face that allows two coordinates to trade loss, an unequal stationary pair has positive second derivative along the trade. Thus every variable group of coordinates within an optimal face must flatten. With $`y=C e^{x_i}`$, such a group needs $`y\le 1`$ for the second derivative to be nonpositive. Three such coordinates would contribute at least $`3/e\gt 1`$ to a sum that equals one. Finally, averaging any two distinct coordinates in the concave range $`y\le1`$ strictly increases the sum. Therefore any flattened pair consists of the two smallest original rates. The other optimum candidate is an unchanged loss spectrum. [Control proof](../science/control.md)

Compare the two scalar roots for your rate list. Idle if it wins and otherwise apply one addressed swap at the midpoint. This exact result uses ideal fast pulses and perfect resolved detection. Eigenbasis-aligned jumps permit a finite sufficient record. For general jumps, fine bins approach the ideal rate. Finite pulse widths and missed events are treated by perturbation bounds on achievable rates. [Implementation](../science/implementation.md) · [Thirty milestones](milestones.md) · [Preskill reading bridge](anchor-bridge.md)

## See why an off-center swap can win

Give the stored qubit an orthogonal absorbing vacuum and let every actual jump be missed independently with probability $`k`$. On a missed event the receiver gets vacuum and the environment retains the quantum state filtered by $`[k(I-S^2)]^{1/2}`$. Calculate the received and lost entropy contributions separately. The same registered-click terms occur on both sides and cancel in coherent information. The channel is degradable if each survival value is at least $`k/(1+k)`$.

Use geometric survival $`s=0.1`$, idle half-gap $`H=0.4`$ and missed-click probability $`k=0.0651591`$. For an imbalance $`h`$, the survival values are $`s e^{h}`$ and $`s e^{-h}`$. A swap at $`0.85T`$ gives $`h=0.28`$. At midpoint $`h=0`$, a balanced input gives capacity $`s-k(1-s)=0.04135681`$ qubits per use. At $`h=0.28`$, input probability $`p=0.393`$ on the more surviving level gives more than $`0.041367154551`$. To compare with idle, use the tangent to the concave input objective at $`p=0.35205454`$ for $`h=0.4`$. It bounds the idle optimum by $`0.041356807905`$.

Next compare the signs of the coefficient of $`h^4`$ where the $`h^2`$ coefficient vanishes. A negative sign gives a range of detector efficiencies with a strict interior optimum. A positive sign keeps the maximizing schedule at an endpoint near the transition. [Imperfect-detection proof](../science/imperfect-detection.md) · [Interval verification](../verification/README.md)
