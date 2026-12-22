"""F1, Chapter 6, fig:var-held-volume-pressure. One mole of argon gets ten kelvin warmer, with the piston locked and with it free."""

from _f1_06 import HOLD_P, HOLD_V, STEEL
from _f1_06c import FREE, GAIN, MOTION, STEP, T_AR

from chb.figlib import BACK, WIDE, figure, tint

GAS = "#8FB8D6"
FLAME = "#B3471B"
P_LOCKED = 1 + STEP / T_AR
assert round(P_LOCKED, 2) == 1.03


@figure("f1-06-held-volume-pressure", size=(WIDE, 2.5), kind="apparatus",
        alt="Two cylinders with one mole of argon each, on a heater. On the left two pins lock the piston: 124.7 joules make the gas ten "
            "kelvin warmer, the volume stays 24.79 litres and the pressure rises to 1.03 bar. On the right the piston is free and has "
            "gone up from a dashed line: 207.9 joules are needed for the same ten kelvin, the pressure stays 1 bar and the volume grows "
            "by 0.83 litres.")
def held_volume_pressure(c):
    low = 3.0
    for x, rise, color, heat, words, held in ((0.0, 0.0, HOLD_V, MOTION, ("+10 K", "1.03 bar", "24.79 L"), "piston locked"),
                                              (6.4, 0.55, HOLD_P, FREE, ("+10 K", "1 bar", f"+{GAIN:.2f} L"), "piston free")):
        c.polygon([(x, 0), (x + 3, 0), (x + 3, low + rise), (x, low + rise)], fill=tint(GAS, 0.6), color="none", width=0, layer=BACK)
        c.path([(x, 4.6), (x, 0), (x + 3, 0), (x + 3, 4.6)], width=1.3)
        c.polygon([(x + 0.04, low + rise), (x + 2.96, low + rise), (x + 2.96, low + rise + 0.32), (x + 0.04, low + rise + 0.32)],
                  fill=STEEL, color="ink", width=0.7)
        if rise:
            c.segment((x - 0.3, low), (x + 3.3, low), width=0.8, dash="dashed")
        else:
            for s in (x - 0.35, x + 2.75):
                c.polygon([(s, low + 0.36), (s + 0.6, low + 0.36), (s + 0.6, low + 0.52), (s, low + 0.52)], fill="ink", color="ink", width=0.5)
        c.polygon([(x + 0.3, -0.5), (x + 2.7, -0.5), (x + 2.7, -0.2), (x + 0.3, -0.2)], fill=tint(FLAME, 0.4), color=FLAME, width=0.8)
        for k in range(3):
            c.arrow((x + 0.7 + 0.8 * k, -0.15), (x + 0.7 + 0.8 * k, 0.55), color=FLAME, width=1.3)
        c.text((x + 1.5, -1.0), f"{heat:.1f} J", pos="center", color=FLAME)
        for k, w in enumerate(words):
            c.text((x + 1.5, 2.45 - 0.6 * k), w, pos="center")
        c.text((x + 1.5, 5.0), held, pos="center", color=color)
