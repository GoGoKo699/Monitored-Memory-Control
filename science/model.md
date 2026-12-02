# Model and theorem

## Monitored storage

A single carrier has $`d\ge2`$ levels. During a hold of length $`T`$, it undergoes fixed Markovian jumps $`L_j=|u_j\rangle\langle v_j|`$ of rank one. The detector resolves every jump in this specified decomposition and sends its label and time to the decoder. The physical jump rates are set by the positive operator

```math
\Gamma=\sum_j L_j^\dagger L_j,\qquad
0\le a_1\le\cdots\le a_d,\qquad a_i=T\lambda_i(\Gamma).
```

The controller may generate any single-carrier Hamiltonian, make ideal instantaneous unitary pulses, and condition those controls on earlier jumps in the same hold. The jump operators are fixed in the laboratory frame. The control rotates the carrier and leaves the detector and bath coupling fixed. Work with a finite list of channels and piecewise regular Hamiltonians and pulses, including limits of such controls for which the instrument exists. Any fixed drift Hamiltonian is included in the total controllable Hamiltonian.

The encoder and decoder may act jointly across arbitrarily many independent uses of a fixed local policy. During a hold the carrier holds the entire quantum payload for that use. No noiseless side memory, quantum environment output, or joint gate between carriers during the holds is supplied. The classical detector record is part of the channel output. The rate is asymptotic entanglement transmission in logical qubits per physical hold, with vanishing error and every outcome counted.

## Capacity and optimal control

For a sorted nonnegative vector $`x`$, define $`C(x)`$ as the unique positive solution in nats of

```math
\sum_{i=1}^{d}\exp[-C(x)e^{x_i}]=1.
```

The [fixed-policy capacity theorem](capacity.md) identifies $`x_i`$ as the negative logs of the squared singular values of the no-click evolution $`K`$. The rate is $`C(x)/\ln 2`$. The decoder uses the clicked record even on runs in which a jump removes the carrier's quantum information.

Set $`\mu=(a_1+a_2)/2`$ and $`b=(\mu,\mu,a_3,\ldots,a_d)`$. The [optimal-control theorem](control.md) is

```math
Q_* = \frac{\max\{C(a), C(b)\}}{\ln 2}.
```

The first term is attained by idling. The second is attained by swapping the two least-damped eigenstates of $`\Gamma`$ at $`T/2`$. The decoder can absorb the final permutation. A degeneracy at the selected pair boundary can be resolved by any choice of eigenvectors with the given rates. The result is continuous at $`T=0`$, where both choices give $`\log_2 d`$.

For conventional transition operators whose input bras are eigenvectors of $`\Gamma`$, the decoder can replace the entire clicked trajectory by the original input-level label. For other rank-one jumps, finite quantization of the fine first-click record approaches the same capacity. [Implementation and limits](implementation.md) gives the readout and accuracy account.

An [absorbing-vacuum extension](imperfect-detection.md) allows independent missed detections and optimizes the rate where the resulting channel is degradable. There, the decoder distinguishes terminal survival from the vacuum and retains all reported outcomes. In that model the optimal schedule can use an off-center swap.

## Physical mechanism

A clicked branch cannot transmit entanglement on a single carrier. Its classical record still matters to a code that spans many carriers. A no-click branch can carry quantum information, but its attenuation biases the surviving state. The quantity optimized is the survival probability times the entropy of the normalized survivor. A pulse that increases survival can lower this product. A partial swap can improve the entropy tradeoff without paying the attenuation of a more lossy third level. The [worked qutrit](examples.md) shows this distinction at finite loss.
