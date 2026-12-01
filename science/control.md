# Optimal storage control

The [capacity theorem](capacity.md) converts a physical control into the root $`C(x)`$, where $`x_i=-\ln s_i(K)^2`$ and the singular values of the no-click propagator $`K`$ are in decreasing order. This section characterizes all such $`x`$ and maximizes the root.

## Reachable loss spectra

In the no-click history, any causal feedback policy reduces to an ordinary prescribed Hamiltonian and pulse schedule. Between pulses,

```math
\dot K(t)=\bigl[-iH(t)-\Gamma/2\bigr]K(t),\qquad K(0)=I.
```

On the $`k`$th exterior power, the Hermitian part of the induced generator is the sum of $`-\Gamma/2`$ acting on the $`k`$ slots. Its largest eigenvalue is $`-\sum_{i=1}^k\lambda_i(\Gamma)/2`$. Differentiating the squared norm of any exterior vector gives a contraction with this exponent. A unitary pulse preserves this norm. Since the norm of the exterior propagator is the product of the largest $`k`$ singular values, we obtain

```math
\sum_{i=1}^{k}x_i\ge\sum_{i=1}^{k}a_i
\quad(1\le k\lt d),\qquad
\sum_{i=1}^{d}x_i=\sum_{i=1}^{d}a_i.
```

The equality follows from the modulus of the determinant. A pulse has unit determinant modulus and the continuous decay rate of $`\ln|\det K|`$ is $`-\operatorname{Tr}\Gamma/2`$. These are the ascending-order majorization inequalities. They put $`x`$ in the convex hull of the permutations of $`a`$, denoted $`P(a)`$.

Every vector in that hull is achievable up to ordering. For a convex combination of permutations, spend the corresponding fractions of the hold in successive permutations of the loss eigenbasis. In the input frame each interval is diagonal. Its negative log survival contributes its assigned permutation of $`a`$ times the interval fraction. An output unitary is irrelevant to the singular values. Thus the hull is exact, including its boundaries.

## At most one pair can benefit from balancing

Let $`C_*=\max_{x\in P(a)}C(x)`$. The maximum exists because $`P(a)`$ is compact and the root is continuous. For every $`x\in P(a)`$, the root sum is strictly decreasing in $`C`$. It follows that the maximum of $`\sum_i g(x_i)`$, with $`g(t)=\exp[-C_*e^t]`$, equals one and is attained by a maximizing loss vector $`x`$.

**Changes occur in blocks of the original spectrum.** Take the smallest face of $`P(a)`$ containing $`x`$ and choose a supporting linear functional that exposes it. After sorting the coordinates of the functional, its equal-coefficient groups receive consecutive entries of the sorted original spectrum by the rearrangement inequality. Their permitted values form a product of the smaller permutation hulls. The point $`x`$ lies in the relative interior of this face. Within a group with a nonconstant original spectrum, the smaller hull has only the sum constraint on its affine span. This follows by subtracting two permutations that differ by a transposition, which spans all pair-transfer directions. Small transfers in both directions are therefore feasible for each pair in such a group.

**Every changed block must be balanced in a concave range.** Put $`y=C_*e^{x_i}`$ and $`z=C_*e^{x_j}`$ for a feasible pair transfer. Stationarity requires $`y e^{-y}=z e^{-z}`$. If $`y\ne z`$, this equality makes their logarithmic mean $`(z-y)/(\ln z-\ln y)`$ equal to one. The arithmetic mean is strictly larger, so $`y+z\gt 2`$. The second derivative of the pair objective is

```math
g''(x_i)+g''(x_j)=y e^{-y}(y+z-2)\gt 0.
```

This contradicts a local maximum. Thus such a group is constant at its mean. At equality of the pair coordinates, the second derivative condition gives $`y\le1`$, since $`g''(t)=y e^{-y}(y-1)`$ for $`y=C_*e^t`$.

**A changed block can involve only the two least-damped levels.** There are at most two coordinates for which $`C_*e^{x_i}\le1`$. Three would contribute at least $`3/e\gt 1`$ to a sum equal to one. Any nonconstant original group therefore has exactly two entries and both are below or at this threshold after balancing. A coordinate from an earlier group would be no larger than the smallest original rate in this changed pair, and hence would also lie below the threshold. Thus the pair must be first. If there is no changed group, the maximizing vector is a permutation of $`a`$. This proves that idling and the midpoint swap exhaust the optimal capacity values.

The proof includes the degenerate cases. A group with constant original entries makes no change to the spectrum, and the pair operation has no effect when $`a_1=a_2`$. If $`d\ge3`$ and $`a`$ is nonconstant, equalizing all entries is strictly suboptimal. At the all-equal root, the common $`y`$ is $`\ln d\gt 1`$, so a feasible infinitesimal pair transfer increases the sum by its strictly positive second derivative. The increase gives a higher root.

## Scalar decision without optimization over waveforms

When $`a_1\lt a_2`$, let $`h=(a_2-a_1)/2`$ and $`y=C(b)e^\mu`$. The contributions from levels three and up cancel when comparing the root sums at $`C(b)`$. The swap wins exactly when

```math
\exp[y(1-e^{-h})]+\exp[-y(e^h-1)]\lt 2.
```

The sum starts at two, has negative slope at zero, is strictly convex, and eventually exceeds two. Its unique positive crossing gives a one-dimensional threshold from the separation of the two least-damped rates. The actual $`y`$ depends on the remaining levels through the capacity equation.

If the controller uses external classical randomness, revealing its independent seed to the decoder can only improve capacity. The same single-use bound applies conditional on each seed and is bounded by $`Q_*`$. Thus such randomness cannot increase the optimum.
