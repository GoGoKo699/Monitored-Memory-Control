# From Preskill to the monitored-memory proof

John Preskill's [*Quantum Shannon Theory*, Chapter 10, arXiv:1604.07450v5](https://arxiv.org/abs/1604.07450v5) gives the entropy and coding tools used in this project. Section numbers below refer to the July 8, 2025 arXiv version. The [worked tutorial](tutorial.md) supplies the model and calculation in one route. [Thirty milestones](milestones.md)

## Entropy and records

Read §§10.2.1–10.2.4 for entropy, mixtures, strong subadditivity and monotonicity. Preskill's $`H(B)`$ is the entropy of the quantum register $`B`$. For a classical record $`J`$, the joint quantum-classical state is block diagonal, so $`H(BJ)=H(J)+\sum_j p_j H(B_j)`$. Use the average branch entropy directly when times are continuous. The physical record is still part of the decoder's information in both cases. See M05–M07 and M14–M15. [Project capacity proof](../science/capacity.md)

Section 10.2.2 introduces majorization through probability vectors and mixing. Here the ordered vector consists of log attenuations. It has a fixed sum and generally does not sum to one. The project derives its own majorization constraint from the controlled dynamics. See M09–M10 and M19–M20. [Project control proof](../science/control.md)

Section 10.2.5 applies relative entropy to the normalized Gibbs state. Here the operator in the exponential is $`W=(KK^\dagger)^{-1}`$, where $`K`$ is the no-click filter. Its expectation is reciprocal no-click probability for a given normalized output. Choose the exponent $`C`$ so that $`\mathrm{Tr}e^{-CW}=1`$. Relative entropy then gives $`S(\sigma)\le C\mathrm{Tr}(W\sigma)`$ in nats. Preskill's default base-two entropy corresponds to dividing this project's $`S`$ and $`C`$ by $`\ln 2`$. See M08 and M16–M17. [Project capacity proof](../science/capacity.md)

## What a click leaves

Section 10.6.6 describes the destruction of input-reference entanglement by a measure-and-prepare channel. The clicked part of the monitored instrument has that form. Factor a rank-one event as an input bra followed by preparation of a fixed carrier ket. The event probability still depends on the input. The no-click output retains quantum information through the filter and gives a separate branch. See M02–M04 and M13. [Physical model](../science/model.md) · [Project capacity proof](../science/capacity.md)

## Coding and converses

Sections 10.7.1 and 10.7.2 define reliable quantum communication by preservation of entanglement with a reference and use coherent information for the converse. Set Preskill's decoded-input reference to the project's reference and his channel output to both the surviving carrier and its record. Conditional entropy gives a convenient form of the data processing comparison. The project bounds the coherent information of every block by the sum of the no-click contributions of its individual cells. See M01, M07, M11 and M14. [Project capacity proof](../science/capacity.md)

Section 10.7.3 introduces degradable channels. A finite instrument with one resolved Kraus operator per outcome fits this framework because a copy of the classical record is a complementary output. Section 10.9.4 gives the unassisted quantum coding lower bound used after first-click records have been made finite. For general jump operators, the project bounds the extra entropy from grouping close rank-one effects before applying that lower bound. See M13–M15. [Project capacity proof](../science/capacity.md)

For a protected absorbing vacuum with an inefficient detector, the complement can retain a quantum output. Use Preskill's definition in §10.7.3, Eq. (10.298), to check that filtering the receiver's survivor can reproduce this missed-click output. Equation (10.276) in §10.7.1 then turns the rate into the difference of two weighted entropies. [Imperfect-detection theorem](../science/imperfect-detection.md)

## From coding to control

The chapter gives the tools to evaluate and communicate through a specified channel. The project additionally derives which no-click spectra coherent controls can realize and optimizes the rate across them. Read the volume contraction bound, then the stationary-pair argument on the reachable spectra. Together they reduce the control to a choice between idle and one midpoint swap. See M18–M25. [Project control proof](../science/control.md) · [Worked qutrit](tutorial.md#work-a-qutrit-from-start-to-finish)
