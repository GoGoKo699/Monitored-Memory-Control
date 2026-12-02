# Thirty milestones

[Learning route](README.md) · [Worked tutorial](tutorial.md) · [Preskill reading bridge](anchor-bridge.md)

The first twelve milestones assemble the storage model and the information measures. The remaining eighteen follow the proof from a fixed monitored channel to an optimal control and its implementation. Each milestone identifies an understanding target and a route into the scientific account.

## Background

### M01 · What does a quantum memory have to preserve?

Explain why preserving the entanglement between an unknown payload and a reference tests whether the memory preserves arbitrary superpositions. This sets the task for all later choices of controls and readout. [Model](../science/model.md) · [Preskill §10.7.1](anchor-bridge.md#coding-and-converses)

### M02 · What does recording a detection outcome change?

Describe an instrument as a channel with a classical outcome and a conditional quantum output. Relate the outcome probability to the trace of the unnormalized output. Depends on M01. [Model](../science/model.md)

### M03 · How does attenuation build without a click?

Derive the short-time no-click update from the Hamiltonian and the sum of the jump intensity operators. Explain how the decay operator accumulates amplitude loss over the hold. Depends on M02. [Model](../science/model.md)

### M04 · What information survives a rank-one jump?

Factor a rank-one jump into an input bra and an output ket. Explain why the click density can depend on the payload while the normalized post-click carrier is already specified by the resolved jump. Depends on M02–M03. [Model](../science/model.md) · [Preskill §10.6.6](anchor-bridge.md#what-a-click-leaves)

### M05 · Why use squared singular values for loss?

Connect each squared singular value of the no-click operator with survival probability along a corresponding input direction. Take the negative logarithm to turn attenuation along a fixed direction into an additive quantity. Depends on M03. [Control proof](../science/control.md)

### M06 · How do we average entropy over a classical record?

Use block diagonality to separate the entropy of the record from the average normalized branch entropy. Explain why revealing finer outcomes can reduce the latter. Depends on M02 and M04. [Capacity proof](../science/capacity.md) · [Preskill §§10.2.2–10.2.4](anchor-bridge.md#entropy-and-records)

### M07 · What does coherent information measure here?

Write coherent information as the negative conditional entropy of the reference given everything delivered to the decoder. Explain why processing the decoder's systems cannot increase it. Depends on M01 and M06. [Capacity proof](../science/capacity.md) · [Preskill §§10.7.1–10.7.2](anchor-bridge.md#coding-and-converses)

### M08 · Why does a Gibbs state solve an entropy problem?

Use nonnegative relative entropy with a normalized exponential state to give a bound on entropy at any mean cost. Identify the state that saturates it. Depends on M06. [Capacity proof](../science/capacity.md) · [Preskill §10.2.5](anchor-bridge.md#entropy-and-records)

### M09 · How do singular values describe the contraction of volumes?

Relate the largest $`k`$-fold product of singular values to the operator norm on the $`k`$-fold exterior power. Recognize the determinant as the full-dimensional case. Depends on M05. [Control proof](../science/control.md)

### M10 · What does it mean for one loss spectrum to majorize another?

Connect partial sums of ordered losses at fixed total with the convex hull of permutations. Reproduce the two-coordinate averaging example and explain why endpoint spectra alone do not settle a nonlinear optimization. Depends on M05 and M09. [Control proof](../science/control.md) · [Preskill §10.2.2](anchor-bridge.md#entropy-and-records)

### M11 · What makes a rate achievable?

Distinguish a one-cell outcome from a code across independent storage uses. Relate high entanglement fidelity and the one-input coherent-information coding lower bound to rate statements. Depends on M01 and M07. [Capacity proof](../science/capacity.md) · [Preskill §§10.7.1, 10.9.4](anchor-bridge.md#coding-and-converses)

### M12 · Which resources belong to the storage problem?

Assemble a channel model with independent cells, fixed resolved jump operators, local in-hold controls, a decoder-side record and arbitrary block operations at the endpoints. Explain which part of the model permits entangling codes and which part restricts control. Depends on M01–M05 and M11. [Model](../science/model.md)

## The capacity and control theorem

### M13 · When can the decoder discard everything after the first click?

Use the known rank-one reset state and the subsequent classical control policy to reconstruct the law of later outputs given the first event. Explain why this compression preserves the full recorded channel up to output processing in both directions. Depends on M04 and M12. [Capacity proof](../science/capacity.md)

### M14 · Why does the no-click contribution upper-bound every code rate?

Follow a purified block encoder through the fine record. Bound its coherent information by average carrier entropy, split that entropy across cells, and use concavity to remove the other cells' records from each single-cell term. Depends on M06–M07, M11 and M13. [Capacity proof](../science/capacity.md)

### M15 · How can a finite decoder record approach the fine-record rate?

Group nearby rank-one click effects and identify the residual entropy that can appear when distinct effects share a label. Explain why this entropy vanishes with fine enough bins and how an ordinary finite-output coding theorem supplies a rate. Depends on M06, M11 and M13–M14. [Capacity proof](../science/capacity.md)

### M16 · How can we use the normalized no-click output as the optimization variable?

Invert the no-click filter to prepare any proposed normalized output. Derive the reciprocal survival probability as the mean of the positive operator $`(KK^\dagger)^{-1}`$. Depends on M05 and M14. [Capacity proof](../science/capacity.md)

### M17 · Why does one scalar equation give the capacity of a fixed schedule?

Apply the Gibbs bound to the entropy divided by reciprocal survival. Explain why setting the partition function to one gives the optimizer and why its root is unique. Depends on M08 and M14–M16. [Capacity proof](../science/capacity.md)

### M18 · What does the midpoint swap do to the two lowest rates?

Trace the two swapped labels through the two halves of storage. Compute their identical integrated losses and identify the physical meaning of any terminal permutation. Depends on M03, M05 and M12. [Control proof](../science/control.md) · [Examples](../science/examples.md)

### M19 · What can arbitrary in-hold drives do to the loss partial sums?

Bound the growth of each exterior-power propagator by the spectral edge of its Hermitian generator. Explain why the Hamiltonian has no direct contribution to that edge and why the total integrated loss stays fixed. Depends on M03, M09–M10 and M12. [Control proof](../science/control.md)

### M20 · Can every majorized loss vector be made physically?

Represent a target loss vector by a convex combination of permutations of the original spectrum and translate the weights into time spent under each basis assignment. Use this construction and M19 to characterize the full control domain. Depends on M10 and M18–M19. [Control proof](../science/control.md)

### M21 · Why fix the root before studying the best control?

At the best rate, use the monotonic decrease of every candidate partition function with the rate to turn the root comparison into a fixed-rate maximization of a sum over loss coordinates. Depends on M17 and M20. [Control proof](../science/control.md)

### M22 · Which coordinates can trade loss at an optimum?

Identify the smallest face of the convex hull containing the optimum and describe its blocks using equal coefficients of a supporting linear functional. Explain why a nonconstant source block admits local pairwise transfers. Depends on M10, M20 and M21. [Control proof](../science/control.md)

### M23 · Why must every movable block flatten?

Recognize that stationary unequal coordinates satisfy equality of the derivative magnitudes $`y e^{-y}`$. Use the logarithmic mean and the second derivative to rule out a maximum at an unequal stationary pair. Depends on M21–M22. [Control proof](../science/control.md)

### M24 · Why can a changed block contain only two coordinates?

Relate the curvature condition for flattened blocks to $`y\le 1`$. Explain how the root normalization rules out three such coordinates and how concavity excludes a distinct lower coordinate outside the flattened pair. Depends on M21–M23. [Control proof](../science/control.md)

### M25 · What is the optimal storage policy?

Combine reachability, face geometry and the rate root to select between idle and the midpoint swap of the two least-damped eigenstates. Explain why this comparison covers the allowed jump-conditioned control policies. Depends on M13 and M17–M24. [Model](../science/model.md) · [Control proof](../science/control.md)

### M26 · How does the two-level memory reach its rate?

Apply the swap to a single decaying qubit. Explain why the no-click branch carries the input undistorted and how its survival probability sets the rate once the clicked basis outcomes are retained. Depends on M13, M17 and M25. [Capacity proof](../science/capacity.md) · [Examples](../science/examples.md)

### M27 · Why can a qutrit gain capacity while surviving less often?

Compute survival and conditional entropy separately for the optimal inputs of an idle memory and a partially balanced qutrit. Check that their products reverse the ranking suggested by survival alone. Depends on M16–M18 and M25. [Worked example](tutorial.md#work-a-qutrit-from-start-to-finish) · [Examples](../science/examples.md)

### M28 · When is idling preferable to balancing?

Use the scalar comparison to explain why weak heterogeneous loss can favor idling. Relate this to the curvature of the fixed-rate objective and compare it with the regime where balancing the two least-damped levels helps. Depends on M21 and M24–M27. [Control proof](../science/control.md) · [Examples](../science/examples.md)

### M29 · What record and timing does the construction need?

Identify the finite sufficient outcome for basis-resolved jumps under permutation control. Distinguish binning resolved events from losing events, and explain how finite pulse duration and missed detections affect the rate guarantee. Depends on M13, M15, M18 and M25. [Implementation](../science/implementation.md)

### M30 · What does the theorem add to detected-jump storage?

Compare the perfect-monitoring control law with the protected-vacuum law under missed detections. Derive the second quantum filter, use degradability to obtain the objective, and follow the interval calculation that certifies an off-center swap. Use the quartic signs to explain the difference between an interior region and a direct endpoint switch. Depends on M07, M12, M25 and M27–M29. [Imperfect-detection theorem](../science/imperfect-detection.md) · [Worked example](tutorial.md#see-why-an-off-center-swap-can-win) · [Related work](../references/RELATED_WORK.md)
