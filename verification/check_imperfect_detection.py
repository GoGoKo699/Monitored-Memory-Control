"""Certify the off-center swap and the local switching regimes."""

from mpmath import iv


iv.dps = 50
LN2 = iv.ln(iv.mpf(2))


def entropy_weight(first, second):
    weight = first + second
    return weight * iv.ln(weight) - first * iv.ln(first) - second * iv.ln(second)


def entropy_derivative(p, first, second):
    x = p * first
    y = (1 - p) * second
    return first * iv.ln((x + y) / x) - second * iv.ln((x + y) / y)


def objective(s, missed, imbalance, p):
    plus = s * iv.exp(imbalance)
    minus = s * iv.exp(-imbalance)
    missed_plus = missed * (1 - plus)
    missed_minus = missed * (1 - minus)

    survival_value = entropy_weight(p * plus, (1 - p) * minus)
    missed_value = entropy_weight(p * missed_plus, (1 - p) * missed_minus)
    derivative = entropy_derivative(p, plus, minus)
    derivative -= entropy_derivative(p, missed_plus, missed_minus)
    return (survival_value - missed_value) / LN2, derivative / LN2


def quadratic(s, missed):
    difference = s - missed * (1 - s)
    return (
        s * ((1 + missed) * LN2 - 1)
        + missed * s**2 / (1 - s)
        + ((1 + missed) * s * (1 - LN2)) ** 2 / difference
    ) / 2


def quartic(s, missed):
    difference = s - missed * (1 - s)
    response = (1 + missed) * s * (LN2 - 1) / (2 * difference)

    def branch(initial_weight, slope):
        total_quadratic = slope / 2 + 2 * response * slope
        total_quartic = slope / 24 + response * slope / 3
        difference_linear = slope + 2 * response * initial_weight
        difference_cubic = slope / 6 + response * slope
        return (
            total_quartic * LN2
            - difference_linear * difference_cubic / initial_weight
            + difference_linear**2 * total_quadratic / (2 * initial_weight**2)
            - difference_linear**4 / (12 * initial_weight**3)
        )

    return branch(s, s) - branch(missed * (1 - s), -missed * s)


def check_off_center_swap():
    s = iv.mpf("0.1")
    maximum_imbalance = iv.mpf("0.4")
    missed = iv.mpf("0.0651591")
    partial_imbalance = iv.mpf("0.28")
    assert s * iv.exp(-maximum_imbalance) - missed / (1 + missed) > iv.mpf("0.0058")

    midpoint = s - missed * (1 - s)
    idle_value, idle_derivative = objective(s, missed, maximum_imbalance, iv.mpf("0.35205454"))
    idle_upper = idle_value + abs(idle_derivative)
    partial_lower, _ = objective(s, missed, partial_imbalance, iv.mpf("0.393"))

    assert idle_upper < iv.mpf("0.041356807905")
    assert partial_lower > iv.mpf("0.041367154551")
    assert partial_lower - midpoint > iv.mpf("0.000010")
    assert partial_lower - idle_upper > iv.mpf("0.000010")
    print("Swap at 0.85 T beats idle and midpoint by more than 0.000010 qubits per hold.")


def check_switching():
    s = iv.mpf("0.1")
    bracket = ("0.0645941021", "0.0645941022")
    assert quadratic(s, iv.mpf(bracket[0])) < 0
    assert quadratic(s, iv.mpf(bracket[1])) > 0
    assert quartic(s, iv.mpf(bracket)) < iv.mpf("-0.00125")

    s = iv.mpf("0.6")
    bracket = ("0.0861755391", "0.0861755393")
    assert quadratic(s, iv.mpf(bracket[0])) < 0
    assert quadratic(s, iv.mpf(bracket[1])) > 0
    assert quartic(s, iv.mpf(bracket)) > iv.mpf("0.0516")
    print("Both curvature transitions and opposite fourth-order signs are interval-certified.")


if __name__ == "__main__":
    check_off_center_swap()
    check_switching()
