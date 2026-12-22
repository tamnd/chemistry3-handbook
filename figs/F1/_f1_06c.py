"""Shared by the figures of F1, Section 6.4: one mole of argon that gets ten kelvin warmer at 1 bar and 25 °C."""

import math

RJ = 8.31446261815324                # J/(mol K), codata2022
STEP, T_AR = 10.0, 298.15            # K
MOTION = 1.5 * RJ * STEP             # J that make the atoms faster: 3/2 R for each mole and kelvin
LIFT = RJ * STEP                     # J that lift the piston: p times the gain in volume, nR for each kelvin
FREE = MOTION + LIFT
V1 = RJ * T_AR / 1e5 * 1000          # L at 1 bar
GAIN = RJ * STEP / 1e5 * 1000        # L
assert (round(MOTION, 1), round(LIFT, 1), round(FREE, 1)) == (124.7, 83.1, 207.9)
assert (round(V1, 2), round(GAIN, 2)) == (24.79, 0.83)
assert math.isclose(1e5 * GAIN / 1000, LIFT)
# The NIST tables for argon at 1 bar and 25 °C have 12.479 and 20.834 J/(mol K).
assert abs(1.5 * RJ / 12.479 - 1) < 0.002 and abs(2.5 * RJ / 20.834 - 1) < 0.003
