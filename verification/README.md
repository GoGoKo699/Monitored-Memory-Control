# Reproducibility

Run from the repository root with Python 3 and NumPy:

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_science.py
python3 verification/check_docs.py
```

The science verifier checks the normalized Gibbs optimizer and its inverse input for representative lossy filters. It tests the strict idle and swap examples, the exact qutrit and qubit roots, and a family of basis-aligned click instruments. It also checks convex mixtures of permuted rates and independently generated products of noncommuting unitary pulses with damping.

The qutrit with integrated losses `(0,1,2)` returns capacities near `0.622706964072` idle, `0.640139999681` with the pair swap, and `0.583075119043` after full balancing. The script uses fixed random seeds and fails on a tolerance violation. Random checks cover the sampled instances. The [capacity](../science/capacity.md) and [control](../science/control.md) arguments establish the general result.

The documentation check verifies local routes and the milestone structure. Hosted mathematical rendering is a separate review.
