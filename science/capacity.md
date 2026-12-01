# Capacity of a photon-counted control schedule

Fix one duration-$`T`$ control schedule in the [monitored model](model.md). The channel returns a $`d`$-dimensional system $`B`$ and a classical record $`X`$ to the receiver. Let $`K`$ be the no-click propagator and let $`s_1,\ldots,s_d`$ be the squared singular values of $`K`$. For finite $`T`$ and finite damping rates, $`0\lt s_i\leq 1`$. Every resolved click has a rank-one jump operator. A block code uses independent copies of this channel, with arbitrary joint encoders and record-dependent joint decoders. Fidelity and rate account for every record. Entropies below use natural logarithms, and the capacity $`Q`$ is in qubits per use.

## Fixed-schedule theorem

For an input state $`\rho`$, write

```math
w=\mathrm{Tr}(K\rho K^\dagger),\qquad
\sigma=K\rho K^\dagger/w .
```

Then $`Q=(\max_\rho wS(\sigma))/\ln 2`$. For $`d\geq 2`$, the unique positive root $`C`$ of

```math
\sum_{i=1}^d e^{-C/s_i}=1
```

equals $`Q\ln 2`$. Writing $`s_i=e^{-x_i}`$ recovers the log-attenuation root in the model. The capacity-achieving input is diagonal in a right singular basis of $`K`$. Its populations are proportional to $`e^{-C/s_i}/s_i`$. For $`d=1`$ the root and the capacity are both zero.

### The first-click record

Before the first click, controls follow the no-click history. A resolved first click $`s`$ at time $`t`$ with mark $`j`$ has a Kraus density proportional to $`L_j K_t`$, where $`K_t`$ is the no-click propagator up to $`t`$. Rank one gives a known output ray and an input effect of the form $`|v_s\rangle\langle v_s|\,\mu(ds)`$ with $`v_s`$ a unit vector. The scalar measure $`\mu`$ absorbs the squared norm of the Kraus density. In particular,

```math
K^\dagger K+\int |v_s\rangle\langle v_s|\,\mu(ds)=I,
\qquad \mu(\text{all clicks})\le d .
```

Conditioned on $`s`$, the joint state is a product of the known post-click system state and a possibly input-dependent state of the reference. All later quantum outputs and record entries can therefore be generated from $`s`$ by a receiver-side channel that prepares the post-jump state and simulates the remaining controlled evolution. A first-click channel that returns $`K\rho K^\dagger`$ on the no-click branch and a fixed pure output with label $`s`$ on clicked branches is equivalent to the full trajectory channel by postprocessing in both directions. The complete first click consists of its time and its resolved mark.

### Converse for arbitrary encoders

Let $`R`$ purify the $`M`$-dimensional message input before encoding. After an arbitrary encoder and $`n`$ uses, condition on the receiver's classical records $`X^n`$. For a finite quantum register $`A`$ and a classical record $`Y`$, $`S(A|Y)`$ denotes the average entropy of the conditional state. Thus $`S(RB^n|X^n)\geq 0`$ even if the encoder discarded an ancillary system.

```math
\begin{aligned}
-S(R|B^nX^n)
&=S(B^n|X^n)-S(RB^n|X^n) \\
&\leq S(B^n|X^n) \\
&\leq \sum_{k=1}^n S(B_k|X^n)
\leq \sum_{k=1}^n S(B_k|X_k).
\end{aligned}
```

The second inequality applies subadditivity conditional on each record string. The third averages over the extra records and uses entropy concavity. The marginal on $`B_kX_k`$ comes from the reduced input to use $`k`$. In that marginal only the no-click branch can have positive output entropy, so $`S(B_k|X_k)=w_kS(\sigma_k)\leq\max_\rho wS(\sigma)`$. Apply coherent-information data processing to the decoder for each record string. Conditional-entropy concavity when averaging the decoded states then gives $`-S(R|\widehat{R})\leq -S(R|B^nX^n)`$ for the decoded register $`\widehat{R}`$. This argument uses only entropies of finite quantum systems. If the decoded state tends to a maximally entangled state on $`M`$ levels in trace distance, its coherent information is at least $`(1-o(1))\ln M-o(1)`$ by conditional-entropy continuity. This proves the rate bound. [Winter, Commun. Math. Phys. 347, 291–313 (2016)](https://arxiv.org/abs/1507.07775)

### Achievability with finitely many record labels

The capacity calculation can use finite record registers even when the first-click time is continuous. For $`0\lt \varepsilon\lt 1`$, partition the first-click labels into finitely many measurable bins $`b`$ so that each ray $`v_s`$ is within Euclidean distance $`\varepsilon`$ of a phase multiple of its bin center $`v_b`$. Compactness of the unit sphere modulo phases gives such a partition. Retain each bin label and prepare a fixed pure state on its branch. The effect of bin $`b`$ is

```math
E_b=\int_{s\in b}|v_s\rangle\langle v_s|\,\mu(ds).
```

This finite-output channel leaves the no-click branch exact. It has a Stinespring representation with orthogonal environment flags for the no-click branch and each bin. On the no-click branch the environment has a scalar block $`w`$. On bin $`b`$ its unnormalized state is $`F_b=\sqrt{E_b}\rho\sqrt{E_b}`$ with trace $`p_b`$. This representation follows by using $`\sqrt{E_b}`$ to prepare the environmental vector and a fixed receiver state for each clicked bin. Tracing over the receiver removes cross terms between the bin flags. Direct-sum entropy in the receiver and environment then gives the coherent information

```math
I_{\mathrm{c}}(\rho)=wS(\sigma)-\sum_b p_b S(F_b/p_b),
```

with zero terms for $`p_b=0`$.

For a bound on the second term, $`F_b`$ shares its eigenvalues with $`G_b=\sqrt{\rho}E_b\sqrt{\rho}`$. Let $`P_b`$ project onto $`\sqrt{\rho}v_b`$ if that vector is nonzero, or let $`P_b=0`$ otherwise. The trace of $`G_b`$ outside $`P_b`$ is at most $`\varepsilon^2\mu(b)`$. Indeed, $`(I-P_b)\sqrt{\rho}`$ annihilates $`v_b`$ and has operator norm at most one. Hence

```math
\delta_b=\mathrm{Tr}G_b-\lambda_{\max}(G_b)
\leq \mathrm{Tr}[(I-P_b)G_b]
\leq \varepsilon^2\mu(b).
```

Set $`\delta=\sum_b\delta_b\leq d\varepsilon^2`$. For $`d\geq 2`$, grouping the top eigenvalue and the rest gives $`p_b S(F_b/p_b)\leq p_b h(\delta_b/p_b)+\delta_b\ln(d-1)`$, with $`h(z)=-z\ln z-(1-z)\ln(1-z)`$. Concavity of $`h`$, with a zero-tail term of weight $`w`$, bounds the sum by $`h(\delta)+\delta\ln(d-1)\to 0`$. For each target rate below $`\max_\rho wS(\sigma)/\ln 2`$, choose a fixed finite partition fine enough to achieve the rate by the finite-dimensional quantum coding theorem. The receiver can form its bins from the count data. [Devetak, IEEE Trans. Inf. Theory 51, 44–55 (2005)](https://arxiv.org/abs/quant-ph/0304127)

## Solving the entropy optimization

Invertibility of $`K`$ allows any density operator $`\sigma`$ as the conditional no-click state, with the normalization determined by $`\rho=wK^{-1}\sigma(K^{-1})^\dagger`$. Let $`F=(KK^\dagger)^{-1}`$. Then

```math
w=\frac{1}{\mathrm{Tr}(F\sigma)},\qquad
\max_\rho wS(\sigma)=
\max_\sigma\frac{S(\sigma)}{\mathrm{Tr}(F\sigma)}.
```

The eigenvalues of $`F`$ are $`1/s_i`$. The function $`C\mapsto\mathrm{Tr}e^{-CF}`$ decreases continuously from $`d`$ to $`0`$. At its unit-trace root, $`\sigma_*=e^{-CF}`$ is a density operator and

```math
D(\sigma\Vert\sigma_*)=
C\mathrm{Tr}(F\sigma)-S(\sigma)\geq 0.
```

Equality at $`\sigma_*`$ proves the formula and gives the optimizing input populations. A polar-decomposition unitary at the receiver can remove the unitary part of $`K`$ without changing the capacity.

## Qubit idle and echo endpoints

For one spontaneous-emission transition with rate $`\gamma`$ and a stable ground level, set $`\eta=e^{-\gamma T}`$. With idle control $`s=(1,\eta)`$ and the capacity equals $`C_{\mathrm{idle}}/\ln 2`$, where

```math
e^{-C_{\mathrm{idle}}}+e^{-C_{\mathrm{idle}}/\eta}=1.
```

Grassl, Ji, Wei, and Zeng already obtain the same idle capacity in their variational formula, Eq. (16), for the qubit detected-jump channel. Their jump probability is $`1-\eta`$. [Phys. Rev. A 82, 062324 (2010)](https://arxiv.org/abs/1008.3350)

A midpoint swap gives $`K=\eta^{1/4}U_{\mathrm{swap}}`$, where $`U_{\mathrm{swap}}`$ interchanges the two levels. Both squared singular values become $`\sqrt{\eta}`$, and $`Q_{\mathrm{echo}}=\sqrt{\eta}`$. A first-half count comes from the initially excited basis state. A second-half first count comes from the initially ground basis state. Those two labels and the no-click label suffice to realize the exact capacity. [Implementation details](implementation.md)

The echo strictly improves on idle at every $`\gamma T\gt 0`$. At the idle root let $`p=e^{-C_{\mathrm{idle}}}`$. Then $`1-p=e^{-C_{\mathrm{idle}}/\eta}`$ and $`C_{\mathrm{idle}}^2/\eta=\ln p\,\ln(1-p)`$. The latter product is uniquely maximized at $`p=1/2`$, where it equals $`(\ln 2)^2`$. To see this, its derivative on $`(0,1/2)`$ has the sign of $`(1-p)\ln(1-p)-p\ln p`$, a strictly concave function with zero values at the two endpoints. Symmetry gives the other half. Here $`p\gt 1/2`$ since $`\eta\lt 1`$, so $`C_{\mathrm{idle}}\lt \sqrt{\eta}\ln 2`$. Both schedules give one qubit per use when $`\gamma T=0`$. For arbitrary $`d`$, the [control theorem](control.md) proves which schedules attain the largest possible root.
