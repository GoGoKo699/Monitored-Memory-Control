# Monitored Memory Control

**How should a multilevel quantum memory be driven when its decay events are monitored?** With perfectly resolved rank-one jumps, the capacity-optimal policy either leaves the memory idle or swaps its two least-damped levels once, halfway through the hold. The comparison covers arbitrary unitary control and jump-conditioned feedback on the carrier. Every run counts toward the rate.

For the integrated loss rates $`a_1\le\cdots\le a_d`$, let $`C(x)`$ be the positive solution of

```math
\sum_{i=1}^d \exp[-C(x)e^{x_i}]=1.
```

Calculate $`C(a)`$ and calculate it again after replacing the two smallest entries by their mean. The larger value, divided by $`\ln 2`$, is the optimal quantum capacity in logical qubits per physical hold.

| Control for a qutrit with integrated losses $`(0,1,2)`$ | Qubits per hold |
| --- | ---: |
| Idle | 0.622707 |
| Swap the two least-damped levels | **0.640140** |
| Balance all three levels | 0.583075 |

## Set the pulse and use the record

1. Diagonalize the supplied loss operator $`\Gamma=\sum_j L_j^\dagger L_j`$. Its eigenbasis defines the levels and its eigenvalues give their rates.
2. Compare the two scalar roots and use the winning schedule. The swap is a single addressed pulse. The decoder can absorb the terminal basis permutation.
3. On each hold, retain the no-click output or the first resolved click label and its time. For basis-resolved transitions, the original source-level label suffices and gives an exact finite record.
4. Decode across independent holds with their records. The [qubit example](science/examples.md#a-monitored-two-level-transition) gives a binary linear encoder and a decoder using elimination and phase correction.

The exact result uses ideal fast pulses, a fixed perfectly monitored jump decomposition, and no quantum side memory during storage. [Implementation and limits](science/implementation.md) gives achievable-rate guarantees for finite-width pulses and general missed detections.

## When the detector misses a jump

In a two-level memory with an absorbing vacuum, a missed jump leaves quantum information in the environment. That changes the control optimum. At geometric survival `0.1`, integrated loss half-gap `0.4`, and detector efficiency `93.48409%`, swapping at `0.85T` beats both idling and a midpoint swap by more than `0.000010` logical qubits per hold. The [imperfect-detection theorem](science/imperfect-detection.md) gives the exact achievable rate in the degradable regime, certifies that example, and identifies two distinct switching laws near equal losses.

## Read the science

| Question | Account |
| --- | --- |
| What are the controls and resources? | [Model and theorem](science/model.md) |
| Why does the no-click propagator determine the capacity? | [Capacity of a fixed policy](science/capacity.md) |
| Why can a general drive never improve on both candidates? | [Optimal storage control](science/control.md) |
| How do the two schedules compare for qubits and qutrits? | [Worked examples](science/examples.md) |
| What changes when the detector misses a click? | [Imperfect-detection theorem](science/imperfect-detection.md) |
| What comes from earlier work on detected decay and control? | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

Use John Preskill's *Quantum Shannon Theory*, v5, through the [reading bridge](learning/anchor-bridge.md). The [30 milestones](learning/milestones.md) and [tutorial](learning/tutorial.md) lead from jump records and coherent information to the qutrit calculation. [Reader guide](llms.txt)

From the repository root:

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_science.py
python3 verification/check_imperfect_detection.py
python3 verification/check_docs.py
```

The finite checks cover the Gibbs optimizer, the perfect-monitoring control branches, aligned instruments and weighted products of noncommuting pulses. Interval arithmetic certifies the off-center swap and the signs that determine local switching. The general theorem follows from the analytical proofs. [Verification](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
