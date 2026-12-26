"""The invented substance of P5 Chapter 7: three steps, and its Raman light at any temperature."""

import math

from _p5_07 import pair

STEPS = {220: 1.0, 310: 0.55, 460: 0.8}  # the step in cm-1 and how strongly it changes the cloud: invented
WIDE = 11.0


def curve(shift, T, nm):
    """The strength at this shift: round lines, with both sides from the crowds of all levels."""
    total = 0.0
    for step, strong in STEPS.items():
        loss, gain = pair(nm, step, T)
        total += strong * (loss * math.exp(-((shift - step) / WIDE) ** 2) + gain * math.exp(-((shift + step) / WIDE) ** 2))
    return total


__all__ = ["STEPS", "curve"]
