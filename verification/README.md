# Reproducibility

Run from the repository root with Python 3:

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_science.py
python3 verification/check_imperfect_detection.py
python3 verification/check_docs.py
```

The science verifier checks the normalized Gibbs optimizer and its inverse input for representative lossy filters. It tests the strict idle and swap examples, the exact qutrit and qubit roots, and a family of basis-aligned click instruments. It also checks convex mixtures of permuted rates and independently generated products of noncommuting unitary pulses with damping.

The qutrit with integrated losses `(0,1,2)` returns capacities near `0.622706964072` idle, `0.640139999681` with the pair swap, and `0.583075119043` after full balancing. The script uses fixed random seeds and fails on a tolerance violation. Random checks cover the sampled instances. The [capacity](../science/capacity.md) and [control](../science/control.md) arguments establish the general result.

The imperfect-detection verifier uses outward-rounded interval arithmetic. It compares the certified lower bound for the off-center schedule with an exact midpoint rate and an upper bound on the optimized idle rate. It also brackets the two curvature transitions and certifies opposite quartic signs. The [imperfect-detection proof](../science/imperfect-detection.md) supplies the exact capacity, the concavity tangent used in the verifier, and the local consequences of those signs.

The documentation check verifies local routes and the milestone structure. Hosted mathematical rendering is a separate review.
