#!/usr/bin/env python3
"""Check the monitored-loss capacity formula and pulse constructions."""

import math

import numpy as np


ATOL = 2e-11
RNG = np.random.default_rng(20261201)


def partition(capacity, integrated_rates):
    return np.exp(-capacity * np.exp(integrated_rates)).sum(axis=-1)


def capacity_nats(integrated_rates):
    integrated_rates = np.asarray(integrated_rates, dtype=float)
    weights = np.exp(integrated_rates)
    lower = math.log(weights.size) / weights.max()
    upper = math.log(weights.size) / weights.min()
    for _ in range(64):
        middle = (lower + upper) / 2
        if partition(middle, integrated_rates) > 1:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2


def equalize_first_pair(integrated_rates):
    result = np.sort(np.asarray(integrated_rates, dtype=float))
    result[:2] = result[:2].mean()
    return result


def control_bound(integrated_rates):
    idle = capacity_nats(integrated_rates)
    swap = capacity_nats(equalize_first_pair(integrated_rates))
    return max(idle, swap)


def entropy(probabilities):
    positive = probabilities[probabilities > 0]
    return -np.dot(positive, np.log(positive))


def check_roots_and_gibbs():
    for dimension in range(2, 9):
        for _ in range(8):
            rates = np.sort(RNG.uniform(0, 5, dimension))
            weights = np.exp(rates)
            answer = capacity_nats(rates)
            gibbs = np.exp(-answer * weights)
            np.testing.assert_allclose(gibbs.sum(), 1, atol=ATOL, rtol=0)
            input_law = gibbs * weights / np.dot(gibbs, weights)
            no_click = input_law / weights
            recovered_law = no_click / no_click.sum()
            np.testing.assert_allclose(recovered_law, gibbs, atol=ATOL, rtol=0)
            np.testing.assert_allclose(
                no_click.sum() * entropy(recovered_law), answer, atol=ATOL, rtol=0
            )
            laws = np.vstack([np.eye(dimension), RNG.dirichlet(np.ones(dimension), 20)])
            for law in laws:
                mask = law > 0
                relative_entropy = np.dot(law[mask], np.log(law[mask] / gibbs[mask]))
                gap = answer * np.dot(law, weights) - entropy(law)
                assert gap >= -ATOL
                np.testing.assert_allclose(gap, relative_entropy, atol=ATOL, rtol=0)


def check_branch_examples():
    rates = np.array([0, 1, 2])
    candidates = [rates, equalize_first_pair(rates), np.full(3, rates.mean())]
    idle, swap, balanced = [capacity_nats(candidate) / math.log(2) for candidate in candidates]
    np.testing.assert_allclose(
        [idle, swap, balanced], [0.6227069640717, 0.6401399996811, 0.5830751190430],
        atol=ATOL, rtol=0,
    )
    assert swap > idle > balanced

    rates = np.array([0, math.log(4), math.log(4)])
    exact = math.log(1 + math.sqrt(2)) / 2
    np.testing.assert_allclose(capacity_nats(equalize_first_pair(rates)), exact, atol=ATOL, rtol=0)
    assert partition(exact, rates) < 1

    narrow = np.array([0, 0.05, 0.1])
    assert capacity_nats(narrow) > capacity_nats(equalize_first_pair(narrow))
    for integrated_difference in [0.1, 0.7, 2, 5]:
        rates = np.array([0, integrated_difference])
        expected = math.log(2) * math.exp(-integrated_difference / 2)
        np.testing.assert_allclose(control_bound(rates), expected, atol=ATOL, rtol=0)
    return idle, swap, balanced


def check_qutrit_grid():
    count = 0
    for rates in [np.array([0, 1, 2]), np.array([0, 0.05, 0.1]), np.array([0, 1, 1])]:
        low, high = np.meshgrid(
            np.linspace(rates[0], rates.mean(), 121),
            np.linspace(rates.mean(), rates[-1], 121),
        )
        middle = rates.sum() - low - high
        valid = (low <= middle + ATOL) & (middle <= high + ATOL)
        grid = np.column_stack([low[valid], middle[valid], high[valid]])
        assert np.max(partition(control_bound(rates), grid)) <= 1 + ATOL
        count += len(grid)
    return count


def check_random_majorization():
    count = 0
    for dimension in range(2, 11):
        for _ in range(50):
            rates = np.sort(RNG.uniform(0, RNG.uniform(0.02, 9), dimension))
            bound = control_bound(rates)
            permutations = np.array([RNG.permutation(rates) for _ in range(5)])
            mixtures = RNG.dirichlet(np.ones(len(permutations)), 12) @ permutations
            first, second = RNG.choice(dimension, size=2, replace=False)
            pairwise = np.tile(rates, (17, 1))
            fraction = np.linspace(0, 1, len(pairwise))
            pairwise[:, first] = rates[first] * fraction + rates[second] * (1 - fraction)
            pairwise[:, second] = rates[second] * fraction + rates[first] * (1 - fraction)
            samples = np.vstack([mixtures, pairwise])
            assert np.max(partition(bound, samples)) <= 1 + ATOL
            count += len(samples)
    return count


def check_noncommuting_pulses():
    count = 0
    for dimension in range(2, 9):
        for _ in range(16):
            rates = np.sort(RNG.uniform(0, 5, dimension))
            durations = RNG.dirichlet(np.ones(5))
            no_click = np.eye(dimension, dtype=complex)
            drift = np.diag(rates)
            for index, duration in enumerate(durations):
                if index:
                    gaussian = RNG.normal(size=drift.shape) + 1j * RNG.normal(size=drift.shape)
                    pulse, _ = np.linalg.qr(gaussian)
                    assert np.linalg.norm(pulse @ drift - drift @ pulse) > 1e-6
                    no_click = pulse @ no_click
                no_click = np.exp(-duration * rates / 2)[:, None] * no_click
            singular_values = np.linalg.svd(no_click, compute_uv=False)
            realized_rates = -2 * np.log(singular_values)
            np.testing.assert_allclose(realized_rates.sum(), rates.sum(), atol=ATOL, rtol=0)
            assert np.all(np.cumsum(realized_rates) >= np.cumsum(rates) - ATOL)
            assert capacity_nats(realized_rates) <= control_bound(rates) + ATOL
            count += 1
    return count


def check_aligned_instrument(rates, durations, pulses):
    dimension = len(rates)
    no_click = np.eye(dimension)
    physical_to_input = np.arange(dimension)
    integrated_rates = np.zeros(dimension)
    decoded_click_effects = np.zeros((dimension, dimension, dimension))
    for index, duration in enumerate(durations):
        segment_rates = duration * rates
        integrated_rates[physical_to_input] += segment_rates
        click_rows = np.sqrt(-np.expm1(-segment_rates))[:, None] * no_click
        for source, click_row in zip(physical_to_input, click_rows):
            decoded_click_effects[source] += np.outer(click_row, click_row)
        no_click = np.exp(-segment_rates / 2)[:, None] * no_click
        if index < len(pulses):
            pulse = pulses[index]
            physical_to_input = physical_to_input[pulse]
            no_click = no_click[pulse]

    no_click = no_click[np.argsort(physical_to_input)]
    expected_no_click = np.diag(np.exp(-integrated_rates / 2))
    expected_effects = np.zeros_like(decoded_click_effects)
    indices = np.arange(dimension)
    expected_effects[indices, indices, indices] = -np.expm1(-integrated_rates)
    np.testing.assert_allclose(no_click, expected_no_click, atol=ATOL, rtol=0)
    np.testing.assert_allclose(decoded_click_effects, expected_effects, atol=ATOL, rtol=0)
    total_effect = no_click.T @ no_click + decoded_click_effects.sum(axis=0)
    np.testing.assert_allclose(total_effect, np.eye(dimension), atol=ATOL, rtol=0)
    return integrated_rates


def check_aligned_examples():
    for rates in [np.array([0, 1]), np.array([0, 1, 2]), np.array([0, 0.05, 0.1, 1])]:
        swap = np.arange(len(rates))
        swap[:2] = [1, 0]
        realized = check_aligned_instrument(rates, [0.5, 0.5], [swap])
        np.testing.assert_allclose(realized, equalize_first_pair(rates), atol=ATOL, rtol=0)
    for dimension in range(2, 8):
        rates = RNG.uniform(0, 2, dimension)
        durations = RNG.dirichlet(np.ones(4))
        pulses = [RNG.permutation(dimension) for _ in range(3)]
        check_aligned_instrument(rates, durations, pulses)


def main():
    check_roots_and_gibbs()
    idle, swap, balanced = check_branch_examples()
    print("Capacity roots, Gibbs variational identity, and branch examples passed.")
    print(f"Qutrit capacities in bits: idle={idle:.12f}, swap={swap:.12f}, balanced={balanced:.12f}")
    grid_count = check_qutrit_grid()
    random_count = check_random_majorization()
    pulse_count = check_noncommuting_pulses()
    print(f"Control bound passed on {grid_count} qutrit grid points, "
          f"{random_count} majorized spectra, and {pulse_count} pulse sequences.")
    check_aligned_examples()
    print("Aligned click decoding, no-click operators, and trace preservation passed.")


if __name__ == "__main__":
    main()
