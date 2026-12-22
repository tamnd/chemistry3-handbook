"""The data set of the data lab of P2, Chapter 8: the constants of ammonia from Bates and Pinching, 1949."""

import math
import os

import numpy as np

from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TABLE = pl.read_table(os.path.join(ROOT, "data", "P2", "bates-pinching-1949", "extract", "table-3.csv"))
DEG, PKA, UPKA, PKB = (np.asarray(TABLE[k], dtype=float) for k in ("t_C", "pKa", "u_pKa", "pKb"))
KELVIN = DEG + 273.15
LN10 = math.log(10)
GAS = 8.314462618                                      # J/(mol K), codata2022


def line(x, y):
    """Slope, intercept, their standard errors and the residuals of the line of least squares, one weight for all."""
    n, mx = len(x), x.mean()
    sxx = ((x - mx) ** 2).sum()
    b = ((x - mx) * (y - y.mean())).sum() / sxx
    a = y.mean() - b * mx
    rest = y - a - b * x
    s = math.sqrt((rest ** 2).sum() / (n - 2))
    return b, a, s / math.sqrt(sxx), s * math.sqrt(1 / n + mx ** 2 / sxx), rest


SLOPE, CUT, U_SLOPE, U_CUT, REST = line(1 / KELVIN, -LN10 * PKA)
assert len(DEG) == 11 and round(SLOPE) == -6284 and round(U_SLOPE) == 5
assert round(-SLOPE * GAS / 1000, 2) == 52.25 and round(U_SLOPE * GAS / 1000, 2) == 0.04
assert abs(-SLOPE * GAS / 1000 - 52.216) < 0.05        # the enthalpy that the authors print, Table 5
