# Read out and implement the storage control

The [storage model](model.md) uses a carrier of dimension $`d`$, fixed monitored rank-one jump operators $`L_\ell`$, and $`\Gamma=\sum_\ell L_\ell^\dagger L_\ell`$. Write $`g=\|\Gamma\|_\infty`$, in units of inverse time. Each carrier has its own reservoir. The storage waveform acts on that carrier alone, and the transmitter and receiver may code across independent repetitions at the endpoints. The optimal ideal waveform from the [control theorem](control.md) is open loop. It either leaves the carrier idle or swaps its two least-damped levels halfway through the duration $`T`$. This chapter gives a finite receiver record and an achievable rate when the swap takes time or reported clicks are missed.

## An exact finite receiver record

Suppose there is an eigenbasis of $`\Gamma`$ in which every counted transition has a single input level. The output $`|u_\ell\rangle`$ of a jump may be any fixed unit vector. Write

```math
L_\ell = \sqrt{r_\ell}\, |u_\ell\rangle\langle i_\ell|.
```

For each carrier, keep the intact carrier on no click. After the first click, keep the resolved label $`\ell`$ and which half of the interval contained it. That pair identifies the input basis index $`i`$. In the first half, $`i=i_\ell`$. In the second half, undo the known swap permutation on $`i_\ell`$. The idle schedule uses just the label. Terminal frame correction on the no-click branch can be incorporated into the receiver's decoder.

Let $`e^{-x_i}`$ be the no-click probability given input level $`i`$. Once the frame is corrected, the finite receiver channel is

```math
\rho \longmapsto K\rho K^\dagger \;\oplus\;
\mathrm{diag}_{i=1}^d \bigl[(1-e^{-x_i})\langle i|\rho|i\rangle\bigr],
\qquad K=\mathrm{diag}_{i=1}^d(e^{-x_i/2}).
```

To see this, let $`K(t)`$ be the no-click propagator just before $`t`$. The first-click effect $`K(t)^\dagger L_\ell^\dagger L_\ell K(t)`$ is proportional to $`|i\rangle\langle i|`$ throughout either half. Given that first event, the jump fixes the carrier output and any later trajectory can be sampled from that fixed state. Thus keeping the initial level $`i`$ gives a channel from the full record to the finite record. It also gives a channel back. Given $`i`$, sample the conditional first label and time from their calibrated distribution for that level, then prepare the corresponding post-jump output and sample subsequent events. On a no-click branch keep the carrier unchanged. Both reductions hold for a carrier entangled with a reference, since all effects grouped under $`i`$ are proportional to the same basis projector. Consequently the finite receiver has the full capacity in the [capacity formula](capacity.md).

The exact receiver uses at most $`d+1`$ classical values per carrier, including the no-click status. It needs a midpoint clock and a detector that resolves the jump label and half. No-click carriers carry the quantum output. This accounting assumes the detection basis is fixed and the jump input bras align with the damping eigenbasis. Rotating or forgetting a detector label is a physical change to the instrument.

## A finite duration for the swap

Replace the midpoint swap by an open-loop pulse of length $`\tau\le T`$, centered at $`T/2`$. Require that its unitary in the absence of decay implement the same level permutation, allowing known diagonal phases and the corresponding receiver frame correction. The bath remains active throughout the experimental pulse. In the square-pulse example, the Hamiltonian on the selected pair is $`\Omega(|1\rangle\langle 2|+|2\rangle\langle 1|)`$ in units with $`\hbar=1`$. A duration $`\tau=\pi/(2\Omega)`$ implements the permutation with known phases. The pulse occupies that portion of the fixed storage time $`T`$.

The half-diamond distance from the ideal channel with the same receiver record is at most $`2g\tau`$. To prove this, compare the finite pulse and the ideal midpoint pulse to a common auxiliary experiment that disables the bath only in the pulse window. Use the same phases in the instantaneous ideal comparator as in the closed-system finite pulse. The phases leave the optimum root invariant. Matching them also matches the subsequent click effects when jump bras are arbitrary. For either real window, the no-click propagator in the unitary interaction picture solves

```math
\dot K_{\mathrm{I}}(t)=-\tfrac12 U(t)^\dagger\Gamma U(t)K_{\mathrm{I}}(t),
\qquad K_{\mathrm{I}}(0)=I.
```

It is a contraction, so $`\|K_{\mathrm{I}}(\tau)-I\|_\infty\le g\tau/2`$. For any input including a reference, the trace-norm error between the two unnormalized no-click outputs is at most $`g\tau`$. The probability of at least one click in the window is at most $`g\tau`$, by integrating the conditional jump intensity, whose sum is bounded by $`g`$. Adding the absolute difference of the click blocks shows that each half-diamond distance to the auxiliary window is at most $`g\tau`$. The outside evolutions and record processing are common channels, so they preserve the resulting upper bound. An idle schedule takes $`\tau=0`$ in this estimate.

## Missed counts

For jumps into a protected absorbing vacuum, the [imperfect-detection theorem](imperfect-detection.md) gives the exact rate on the degradable branch and a certified example where the optimal swap is off-center. The following continuity bound applies to a general open-loop rank-one jump model.

Model detector efficiency $`\eta`$ by independently retaining each real click with probability $`\eta`$ while preserving its label and time. Assume no false counts and an open-loop waveform. Under a coupling of the two receiver records built from the same physical trajectories, the quantum output and record agree whenever every click is retained. The expected number of actual jumps over $`T`$ is at most $`gT`$ for every input, also if it is entangled with a reference. The trajectories on which a click is missed have total probability at most $`(1-\eta)gT`$. The half-diamond distance from perfect detection for the same waveform is bounded by that probability. The first detected click can be later than the actual first click, and missing all clicks can place a disturbed carrier in the reported no-click branch. Both cases are included in the bound.

## Finite time bins for general rank-one jumps

For jump bras that are arbitrary vectors, retain the first registered label and a time bin instead of an exact time. Keep the carrier when no click is reported and discard it on a click. Use bins of length at most $`\Delta`$ that split at the midpoint when there is an ideal swap. With $`m`$ jump labels this needs at most $`1+m(\lceil T/\Delta\rceil+1)`$ record values. The following bound treats the perfect ideal waveform first and therefore also covers arbitrary jump output states.

For a fixed input purification, let $`A_\ell(t)`$ be the unnormalized reference state after detecting first label $`\ell`$ at $`t`$ and discarding the carrier. Its rank is at most one. Within each half of the ideal waveform,

```math
\|A_\ell(t)-A_\ell(s)\|_1\le g\,\|L_\ell\|_\infty^2 |t-s|.
```

Indeed, $`\|\dot K(t)\|_\infty\le g/2`$ between pulses. Differentiating the first-click effect gives an operator-norm bound of $`g\|L_\ell\|_\infty^2`$. The same bound controls the conditional reference state in trace norm by duality. In a bin $`J`$ of width $`w`$, replace its unnormalized reference state $`\int_JA_\ell(t)\,dt`$ by the pure reference state at the midpoint of the bin, scaled to the actual bin probability. When that midpoint has zero weight, use any pure reference state. The trace-norm difference is at most twice $`\int_J\|A_\ell(t)-A_\ell(t_{\mathrm{mid}})\|_1\,dt`$, by the triangle inequality and the adjustment of the trace. The no-click state stays the same. Since $`\sum_J w^2\le T\Delta`$ and $`\sum_\ell\|L_\ell\|_\infty^2=\mathrm{Tr}\Gamma`$ for rank-one jumps, the half-trace distance from this comparison state is at most

```math
\epsilon_{\mathrm{bin}}=\frac{g T\,\mathrm{Tr}(\Gamma)\,\Delta}{4}.
```

The comparison state has exactly the ideal coherent information for the chosen input. Its classical click blocks carry pure reference states and make zero contribution to $`-S(R\mid B)`$. Its no-click block coincides with the ideal one. For aligned jumps with the exact finite record above, set $`\epsilon_{\mathrm{bin}}=0`$.

## An achievable rate

Measure rates in qubits per carrier per storage interval. Define

```math
\begin{aligned}
\epsilon &= \min\{1,\;2g\tau+(1-\eta)gT+\epsilon_{\mathrm{bin}}\},\\
f_d(\epsilon)&=2\epsilon\log_2 d+
 (1+\epsilon)h_2\!\left(\frac{\epsilon}{1+\epsilon}\right).
\end{aligned}
```

Use the input that achieves $`Q_{\mathrm{ideal}}`$ for the chosen ideal waveform. For its purification the actual output with the finite record is within half-trace distance $`\epsilon`$ of the comparison state. Continuity of $`S(R\mid B)`$ gives an actual coherent information of at least $`Q_{\mathrm{ideal}}-f_d(\epsilon)`$. The dimension in this bound is that of the reference, at most $`d`$, irrespective of the size of the receiver record. For a fixed independently repeated implemented channel, quantum channel coding achieves every positive rate below this bound. The implemented channel may have a different optimizer. The same bound certifies a swap advantage whenever $`f_d(\epsilon)\lt Q_{\mathrm{ideal}}-Q_{\mathrm{idle}}`$, with the right-hand side computed under ideal detection. [Winter's conditional entropy bound](https://arxiv.org/abs/1507.07775) · [Devetak's coding theorem](https://arxiv.org/abs/quant-ph/0304127)

For example, the dimensionless qutrit damping spectrum $`(0,\ln 4,\ln 4)`$ gives $`Q_{\mathrm{ideal}}\approx0.635777`$ with the swap and $`Q_{\mathrm{idle}}\approx0.626382`$ for idle storage. An aligned receiver with $`\epsilon\le 5\times10^{-4}`$ retains the certified advantage, since $`f_3(5\times10^{-4})\approx0.007789`$. This is a sufficient error budget in the stated model. The required control resources include the pulse amplitude and width, calibrated decay rates, a resolved detector, the classical record, and endpoint quantum coding. [Project overview](../README.md)
