#!/usr/bin/env python3
"""Monte Carlo NPV demo for infrastructure project risk analysis."""

import numpy as np
import pandas as pd


def main() -> None:
    rng = np.random.default_rng(42)
    n_sim = 10_000
    costs = rng.normal(1_000_000, 150_000, size=n_sim)
    benefits = rng.normal(1_200_000, 200_000, size=n_sim)
    npv = benefits - costs
    print(pd.Series(npv).describe())
    print(f"P(NPV < 0): {(npv < 0).mean():.2%}")


if __name__ == "__main__":
    main()
