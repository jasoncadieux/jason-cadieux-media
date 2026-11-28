"""Wallet Math: deterministic, unit-tested calculations (gate G3)."""


def monthly_pi(principal: float, annual_rate_pct: float, years: int = 30) -> float:
    """Monthly principal + interest on a fixed-rate loan."""
    n = years * 12
    if annual_rate_pct == 0:
        return principal / n
    r = annual_rate_pct / 100 / 12
    return principal * r / (1 - (1 + r) ** -n)


def total_interest(principal: float, annual_rate_pct: float, years: int = 30) -> float:
    return monthly_pi(principal, annual_rate_pct, years) * years * 12 - principal


def pct_of(value: float, pct: float) -> float:
    return value * pct / 100


def r2(x: float) -> float:
    return round(x + 1e-9, 2)


def _tests() -> None:
    assert r2(monthly_pi(400_000, 6.0)) == 2398.20
    assert r2(monthly_pi(360_000, 0)) == 1000.00
    assert r2(monthly_pi(400_000, 7.21)) == 2717.86
    assert r2(monthly_pi(400_000, 6.23)) == 2457.67
    assert round(total_interest(400_000, 7.21) - total_interest(400_000, 6.21)) == 95540
    assert r2(pct_of(416_700, 10)) == 41670.00
    # percentage points vs percent: 7.21% -> 6.21% is 1 point, ~13.9% relative
    assert round((7.21 - 6.21), 2) == 1.00
    assert round((7.21 - 6.21) / 7.21 * 100, 1) == 13.9


if __name__ == "__main__":
    _tests()
    print("wallet math tests: PASS")
