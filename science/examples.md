# Two- and three-level examples

## A monitored two-level transition

Take $`L=\sqrt\gamma|0\rangle\langle1|`$ and set $`r=e^{-\gamma T/2}`$. A midpoint $`X`$ pulse makes the no-click operator $`\sqrt r X`$, which becomes $`\sqrt r I`$ in the input frame. On clicked runs, the first click and its half interval reveal the original basis label. The resulting channel is the direct sum of $`r\,\mathrm{id}`$ on the intact flag and $`(1-r)\Delta_Z`$ on the clicked flag, where $`\Delta_Z`$ measures and reports the original $`Z`$ value. Its rate is $`r`$ qubits per hold.

A binary linear code gives a direct implementation of rates below $`r`$. Choose a binary $`n\times k`$ encoder matrix $`G`$ and encode the computational string $`u`$ coherently as the product $`X`$-basis string $`Gu`$. Measuring clicked positions in the $`Z`$ basis contributes a known phase from the reported bits. On the surviving positions the encoding is invertible if the surviving rows of $`G`$ have rank $`k`$. A linear circuit inverts them and the decoder cancels the recorded phase. For independent survival flags and a random binary matrix, the rank failure probability given $`m\ge k`$ surviving rows is at most $`2^{k-m}`$. For every fixed rate below $`r`$, the large-deviation probability of too few survivors and the rank-failure bound both tend to zero. A failed rank test returns a fixed state and counts toward the overall error.

## A partial swap helps a qutrit

Let the excited levels decay to the ground level through distinct resolved transitions, with integrated loss spectrum $`a=(0,1,2)`$. Compare three schedules using the same time, detection and endpoint coding.

| Schedule | No-click log losses | Logical qubits per hold |
| --- | --- | ---: |
| Idle | $`(0,1,2)`$ | 0.622707 |
| Swap levels with rates 0 and 1 halfway through | $`(1/2,1/2,2)`$ | **0.640140** |
| Cycle all three levels for equal times | $`(1,1,1)`$ | 0.583075 |

For the swap, $`C`$ solves $`2\exp(-C e^{1/2})+\exp(-C e^2)=1`$. The winning schedule uses the long-lived pair and leaves the shortest-lived state available at its original rate. It reaches capacity with a lower no-click probability at its optimizing input than idling reaches at its own optimizing input. The entropy of the successful branch more than compensates for the change in probability.

The strict gain can also be shown exactly. Use $`a=(0,\ln4,\ln4)`$. With $`y=2C(b)`$, the swap equation becomes $`2e^{-y}+e^{-2y}=1`$, giving $`y=\ln(1+\sqrt 2)`$. The [scalar decision](control.md#scalar-decision-without-optimization-over-waveforms) reduces to $`e^{y/2}+e^{-y}\lt 2`$. It holds at this $`y`$ since $`e^{y/2}\lt  (1+\sqrt5)/2`$, the next positive root of the threshold equation after substituting $`z=e^{y/2}`$. This proves a strict gain over idle using exact arithmetic and the all-level average is strictly suboptimal by the [control theorem](control.md#at-most-one-pair-can-benefit-from-balancing).

## A qutrit can favor idling

At $`a=(0,0.05,0.10)`$ idling gives about 1.507787 qubits per hold, while the swap gives about 1.507765. The preference flips because the root now lies in the region $`C(a)\gt 1`$, where the root-sum function is strictly convex over the whole allowed loss interval. In this range, majorization favors preserving the original spectrum.
