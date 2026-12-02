# Optimal swaps with missed detections

A qubit stored in two lossy levels can benefit from a swap away from the midpoint when the jump detector misses events. The exact rate in a degradable regime and a finite witness below establish this effect under the same per-hold accounting as the [perfect-monitoring result](model.md).

## Absorbing loss model

The payload starts in a finite-dimensional subspace. A fixed collection of rank-one jumps sends the payload into one orthogonal, stable vacuum state. All allowed unitary controls preserve the payload and vacuum subspaces. The vacuum absorbs the jump, so each hold has at most one actual click. An actual click is reported with probability $`1-k`$, independently of its label, time, and the input. Reported events are resolved and there are no false counts. The terminal vacuum can be distinguished from survival without disturbing the payload. The encoder and decoder may code across independent holds, with every hold counted. There is no side memory during storage.

A registered click leaves only the vacuum. Subsequent vacuum-preserving controls cannot change the delivered information. The drive before any report is an open-loop waveform. Let $`K`$ be its no-jump propagator and $`E_x`$ the rank-one effect for a resolved event $`x`$. The sum or integral of all actual event effects is $`I-K^\dagger K`$. The polar unitary of $`K`$ can be undone at the receiver. Define

```math
S=(K^\dagger K)^{1/2},\qquad
C=[k(I-S^2)]^{1/2}.
```

The receiver takes $`S\rho S`$ in the survival branch, a vacuum with weight $`\mathrm{Tr}(C^2\rho)`$ for a missed click, and the vacuum and resolved record $`x`$ for a reported click. The two kinds of vacuum are distinguishable by the classical record.

## Exact capacity for a fixed degradable waveform

For a finite rank-one record, the complementary channel takes $`C\rho C`$ on the missed branch, a vacuum with weight $`\mathrm{Tr}(S^2\rho)`$ for survival, and the same classical click probabilities as the receiver. One dilation assigns orthogonal payload and vacuum spaces to the two quantum outputs. A no-click amplitude puts $`S|\psi\rangle`$ at the receiver and the vacuum in the complement. A missed-click amplitude puts the vacuum at the receiver and $`C|\psi\rangle`$ in the complement. Each reported amplitude appends an orthogonal copy of its classical label to both outputs. Its rank-one Kraus operator makes the normalized output on each side fixed. These branches give a trace-preserving isometry because

```math
S^2+C^2+(1-k)\sum_x E_x=I.
```

In the common eigenbasis write $`s_i`$ for the eigenvalues of $`S^2`$ and $`c_i=k(1-s_i)`$ for those of $`C^2`$. When all $`s_i\ge c_i`$, the receiver can simulate the complement. Apply the filter $`CS^{-1}`$ to the surviving output. Its success produces $`C\rho C`$, and its failure and the receiver's unreported vacuum both produce complementary vacuum. Copy the reported records. The filter is a contraction under the stated condition. In particular, a sufficient degradability condition is

```math
\min_i s_i\ge \frac{k}{1+k}.
```

Thus coherent information is concave and single-letter capacity applies. The reported records contribute the same entropy to both outputs. With $`F(x_1,\ldots,x_d)=(\sum_i x_i)\ln(\sum_i x_i)-\sum_i x_i\ln x_i`$ and $`0\ln0=0`$, the exact rate in logical qubits per physical hold is

```math
Q(S)=\frac{1}{\ln 2}\max_{p\in\Delta_d}
\left[ F((p_i s_i)_i)-F((p_i c_i)_i) \right].
```

To see why diagonal inputs suffice, first cancel the reported-record and scalar branch terms in the entropy difference. What remains is the survival-weighted entropy of the normalized $`S\rho S`$ minus the analogous missed-click entropy of $`C\rho C`$. This expression is invariant under diagonal phase conjugation. Concavity of coherent information then shows that the diagonal phase average does at least as well as any input. A fixed finite rank-one record implements the calculation exactly. For aligned jumps and permutation controls the original payload level identifies the click effect up to a scalar, so keeping this level suffices even when click times vary.

For a continuous resolved record, the same rate is exact as a supremum. For achievability, partition the click time and label into finitely many bins and use the coherent-information coding bound. In a bin with effect $`E_b=\int_b E_x`$, the complementary reported contribution has the extra entropy of the normalized $`\sqrt{\rho}E_b\sqrt{\rho}`$. This averages to zero as the bin mesh shrinks, by the [rank-one bin estimate](capacity.md#achievability-with-finitely-many-record-labels). Neither quantum filter changes in this limit. For the converse, any finite partition can be simulated by discarding the refinement in the finite, rank-one spectral refinement of its effects. The refined channel has the same $`S,C`$ and hence has capacity $`Q(S)`$. This also bounds a decoder using the exact record. At each fixed block length, a measurable record-dependent decoding channel can be approximated in mean by a decoder using finite rectangular partitions of the per-hold records. For a finite transmitted and decoded block, identify decoding channels with their finite-dimensional Choi matrices. The actual record distribution is dominated by a finite measure obtained from effect traces. Simple functions on finite rectangular partitions are dense for this measure, and conditional averages of channels are channels. The averaged output therefore converges in trace norm. Applying the bound to the approximating decoder at each block length proves the fine-record converse.

## The qubit control parameter

Let the idle integrated losses be $`a_1\le a_2`$, set $`s=\exp[-(a_1+a_2)/2]`$, and let $`H=(a_2-a_1)/2`$. The [reachable-spectrum theorem](control.md#reachable-loss-spectra) gives all pairs

```math
s_+=s e^h,\qquad s_-=s e^{-h},\qquad 0\le h\le H.
```

For $`H\gt 0`$, a single swap at time $`\tau/T=(1+h/H)/2`$ realizes the pair, with a terminal permutation that the decoder absorbs. Idling gives $`h=H`$ and the midpoint gives $`h=0`$. We require $`s e^{-H}\gt k/(1+k)`$ when optimizing across this entire interval. Put $`c_\pm=k(1-s_\pm)`$. The objective in nats for a fixed $`h`$ is the maximum over $`0\le p\le1`$ of

```math
f(p,h)=F(p s_+,(1-p)s_-)-F(p c_+,(1-p)c_-).
```

For strictly positive $`s_\pm,c_\pm`$, its second derivative in $`p`$ is negative in the strictly degradable region. Indeed, the positive factor in the second derivative of the first entropy is

```math
\frac{s_+s_-}{p s_+ +(1-p)s_-}
=\frac{1}{p/s_-+(1-p)/s_+},
```

times $`1/[p(1-p)]`$. This factor strictly exceeds its counterpart with $`c_\pm`$. The endpoint cases follow by continuity where needed. This also supplies the global upper bound $`f(p,h)+|\partial_p f(p,h)|`$ for any interior trial $`p`$ by a concavity tangent.

## A certified off-center swap

Take $`s=0.1`$, $`H=0.4`$, and missed-click probability $`k=0.0651591`$. The least reachable survival exceeds the degradability cutoff by more than $`0.0058`$. At $`h=0.28`$, the swap is at $`0.85T`$. Both bounds in the table use outward-rounded intervals. For the partial swap, use the trial input $`p=0.393`$. For idle, use a concavity tangent at $`p=0.35205454`$. The midpoint rate is exactly $`s-k(1-s)`$.

| Schedule | Qubits per physical hold |
| --- | ---: |
| Midpoint swap | 0.041356810000 |
| Idle, upper bound | 0.041356807905 |
| Swap at 0.85 times the hold, lower bound | **0.041367154551** |

The partial swap has a strictly larger rate by more than $`10^{-5}`$ qubits per hold. Thus every maximizing control spectrum at these parameters has $`0\lt h\lt H`$. This comparison includes the entire code optimization for both endpoints.

## The switching law near equal losses

Consider fixed $`0\lt s\lt 1`$, small $`H`$, and missed-click rates near a curvature transition. Write $`J(h)=\max_p f(p,h)`$ in nats, $`\lambda=\ln2`$, and $`D=s-k(1-s)\gt 0`$. In a neighborhood of $`h=0`$, strict input concavity gives a unique interior maximizer. The analytic implicit function theorem and the symmetry $`p\mapsto1-p,\ h\mapsto-h`$ yield

```math
p(h)=\frac12+A h+O(h^3),\qquad
J(h)=D\lambda+C_2h^2+C_4h^4+O(h^6).
```

The first response and curvature are

```math
\begin{aligned}
A&=\frac{(1+k)s(\lambda-1)}{2D},\\
2C_2&=s[(1+k)\lambda-1]+\frac{k s^2}{1-s}
    +\frac{(1+k)^2s^2(1-\lambda)^2}{D}.
\end{aligned}
```

For completeness, the coefficient $`C_4`$ is obtained by the following algebra. In either branch write the bare weights as $`r\pm b_1h+b_2h^2\pm b_3h^3+b_4h^4+O(h^5)`$. For survival the tuple is

```math
(r,b_1,b_2,b_3,b_4)=(s,s,s/2,s/6,s/24).
```

For missed clicks it is $`(k(1-s),-ks,-ks/2,-ks/6,-ks/24)`$. Define

```math
m_2=b_2+2A b_1,\quad m_4=b_4+2A b_3,\quad
z_1=b_1+2A r,\quad z_3=b_3+2A b_2.
```

The branch entropy is the total weight times the binary entropy of its normalized difference. With total weight $`m`$ and difference $`z`$ its expansion is

```math
m\lambda-\frac{z^2}{2m}-\frac{z^4}{12m^3}+O(z^6).
```

Subtract the missed branch from survival. At order $`h^2`$ the resulting coefficient before maximizing is a strictly concave quadratic in $`A`$, with second derivative $`-4D`$. Its optimizer is the $`A`$ above. The $`h^3`$ correction to $`p(h)`$ contributes at order $`h^4`$ only through the first derivative of that quadratic, which vanishes. It follows that $`C_4`$ is the difference between the two branch coefficients

```math
m_4\lambda-\frac{z_1z_3}{r}
  +\frac{z_1^2m_2}{2r^2}-\frac{z_1^4}{12r^3}.
```

The expression for $`C_2`$ is strictly increasing in $`k`$ on the degradable branch, since each $`k`$-dependent term in $`2C_2`$ has a positive derivative there. At $`k=0`$ it is negative. At the upper edge of the branch it is positive, by the divergence at $`D=0`$ or by the positive first term at $`k=1`$ when $`s\gt 1/2`$. Thus $`C_2`$ has a unique zero $`k_c`$ in the interior. The [interval verifier](../verification/README.md) brackets the two zeros used here and certifies the sign of $`C_4`$ throughout each bracket.

| Geometric survival | Bracket for the critical missed-click rate | Sign of the fourth-order coefficient at the transition |
| --- | --- | :---: |
| 0.1 | (0.0645941021, 0.0645941022) | − |
| 0.6 | (0.0861755391, 0.0861755393) | + |

To read the local control law, set $`y=h^2`$ and regard $`J`$ as analytic in $`y`$. All derivatives below are evaluated at fixed $`s`$. In the negative case, $`J`$ is strictly concave in $`y`$ near $`(0,k_c)`$. For sufficiently small $`H\gt 0`$ and $`k`$ near $`k_c`$, the midpoint is optimal up to $`k_c`$, the optimum is interior above $`k_c`$ until the derivative at $`y=H^2`$ vanishes, and idle is optimal from that boundary upward. This upper boundary is

```math
k_{\rm idle}(H)=k_c-\frac{2C_4(k_c)}{C_2'(k_c)}H^2+O(H^4).
```

In the positive case, $`J`$ is strictly convex in $`y`$ in the same local sense. Only endpoints can maximize, and their rate difference divided by $`H^2`$ is $`C_2+C_4 H^2+O(H^4)`$. They tie at

```math
k_{\rm tie}(H)=k_c-\frac{C_4(k_c)}{C_2'(k_c)}H^2+O(H^4),
```

with the midpoint favored below the tie and idle above it. The strict derivative $`C_2'(k_c)\gt 0`$ justifies both boundary expansions and the signs on either side.

The off-center witness is a finite-imbalance result. The switching law is local in imbalance and detector efficiency. The single-letter optimization covers waveforms satisfying the degradability condition, and the all-waveform statements use parameters for which that condition holds throughout the reachable interval.

[Physical model](model.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
