# Related work and proof dependencies

## Detected decay

Grassl, Ji, Wei, and Zeng's *Quantum Capacity Approaching Codes for the Detected-Jump Channel* defines a qubit instrument with the detected jump label in the output, establishes degradability, and obtains the fixed idle channel's variational capacity in Eq. (16). The present [fixed-policy calculation](../science/capacity.md) contains that expression as its idle qubit specialization. The new control question allows the carrier to be driven during the storage interval while keeping the readout fixed. [Phys. Rev. A 82, 062324 (2010)](https://arxiv.org/abs/1008.3350)

Chessa and Giovannetti study capacity for several multilevel amplitude-damping channels. Their communication output is the damped quantum system. The monitored output here includes the resolved jump record and the carrier controls act within the hold. The larger output changes both the capacity expression and the optimization. [Commun. Phys. 4, 22 (2021)](https://www.nature.com/articles/s42005-021-00524-4)

## Measurement reversal and feedback

Korotkov and Keane's uncollapsing protocol uses swaps and measurement reversal on selected trajectories to protect qubit coherence. Mehta et al. use a midpoint logical swap to echo unequal no-jump decay in a superconducting dual rail. The two-level no-click compensation mechanism is inherited. The [control theorem](../science/control.md) optimizes asymptotic rate with every branch included and finds that complete balancing is strictly suboptimal for nonconstant spectra in dimension three and higher. [Korotkov and Keane (2010)](https://doi.org/10.1103/PhysRevA.81.040103) · [Mehta et al., Appendix G](https://arxiv.org/html/2503.10935v2#A7)

Gregoratti and Werner derive environment-assisted error correction and study optimal finite-time channel fidelity under discrete-time classical feedback. Smolin, Verstraete, and Winter study asymptotic entanglement assistance with an assisting party's measurement as a resource. The present model fixes the rank-one detector decomposition, allows unitary controls on the monitored carrier, and optimizes the resulting recorded channel's quantum capacity. [Gregoratti and Werner (2004)](https://arxiv.org/abs/quant-ph/0403092) · [Smolin, Verstraete, and Winter (2005)](https://arxiv.org/abs/quant-ph/0505038)

## Dissipative control and coding

Dive, Burgarth, and Mintert use singular-value majorization to bound coherent control of dissipative dynamical maps. The [proof here](../science/control.md#reachable-loss-spectra) works on the no-click propagator and uses its exact reachable hull. It then combines that hull with the entropy-per-attenuation objective. The decisive step uses the objective's change of curvature and the fact that at the capacity root its terms sum to one. [Phys. Rev. A 94, 012119 (2016)](https://doi.org/10.1103/PhysRevA.94.012119)

We use Devetak's coherent-information coding theorem, Devetak and Shor's degradable-channel result, and Winter's conditional-entropy continuity bound. The finer-to-finite record approximation is developed in the [capacity](../science/capacity.md#achievability-with-finitely-many-record-labels) and [implementation](../science/implementation.md#finite-time-bins-for-general-rank-one-jumps) accounts. [Devetak (2005)](https://arxiv.org/abs/quant-ph/0304127) · [Devetak and Shor (2005)](https://arxiv.org/abs/quant-ph/0311131) · [Winter (2016)](https://arxiv.org/abs/1507.07775)

## Loss with missing records

Filippov treats a fixed polarization-dependent loss filter with a vacuum erasure output. Equation (3) gives the unequal survival model and Proposition 14 exhibits superadditivity for survival values on opposite sides of the degradability boundary. With every actual click missed, the protected-vacuum channel in the [imperfect-detection theorem](../science/imperfect-detection.md) reduces to a generalized erasure channel of this form. The partially counted case adds a shared resolved record and attenuates the complementary quantum filter. The result here optimizes the reachable pair of survival values and certifies where an off-center swap wins within the degradable regime. [J. Phys. A 54, 255301 (2021)](https://arxiv.org/abs/2101.05686)

## Nearby storage and detector models

[Quantum Dual-Rail Erasure Control](https://github.com/GoGoKo699/Quantum-Dual-Rail-Erasure-Control) optimizes drive-limited worst-input survival and exact erasure for two rails with an endpoint vacuum flag. [Partial Monitoring Capacity](https://github.com/GoGoKo699/Partial-Monitoring-Capacity) compares separable and joint helper measurements on a split field. The present control optimum keeps the detector fixed and compares all physically accessible no-click spectra for an arbitrary finite number of levels.

[BibTeX](references.bib) · [Scientific account](../science/README.md)
