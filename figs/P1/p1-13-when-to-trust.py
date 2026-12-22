"""P1, Chapter 13, fig:gas-when-to-trust. How far carbon dioxide is from the law at 14 places of pressure and temperature."""

from _p1_13 import AIR, MERCURY, PUSH, tint
from _p1_13_real import HOT, VOLUME, factor

from chb.figlib import FULL, figure

P, TEMPS = (1, 10, 100, 400), (300, 400, 600, 900)
OFF = {(t, p): 100 * (factor(p, v, t) - 1) for (t, p), v in HOT.items()}
OFF.update({(300, p): 100 * (factor(p, VOLUME["CO2"][p]) - 1) for p in (1, 10)})
assert len(OFF) == 14 and sum(abs(v) < 1 for v in OFF.values()) == 6


def shade(v):
    """Pale for a small miss. Blue: the gas takes less room than the law says; orange: more."""
    k = 0.93 if abs(v) < 1 else 0.7 if abs(v) < 5 else 0.35
    return tint(AIR if v < 0 else PUSH, k)


def words(v):
    """The miss in percent, with one digit."""
    return "0.0 \\%" if abs(v) < 0.05 else f"{v:+.1f} \\%".replace("-", "−")


@figure("p1-13-when-to-trust", size=(FULL, 2.6), kind="phase-map",
        alt="Sixteen tiles for carbon dioxide, with the pressure from 1 to 400 bar to the right and the temperature from 300 to "
            "900 kelvin upward. Each tile says how far the volume is from the simple law. At 1 bar the miss is below 1 percent "
            "at all temperatures. At 300 kelvin and 10 bar it is minus 5 percent, at 400 kelvin and 100 bar minus 18 percent, at "
            "900 kelvin and 400 bar plus 10 percent. At 300 kelvin and 100 or 400 bar it is a liquid.")
def when_to_trust(c):
    w, h = 2.7, 1.15
    for i, p in enumerate(P):
        for j, t in enumerate(TEMPS):
            x, y = i * w, j * h
            v = OFF.get((t, p))
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], width=0.8,
                      fill=tint(MERCURY, 0.75) if v is None else shade(v))
            c.text((x + w / 2, y + h / 2), "liquid" if v is None else words(v))
        c.text(((i + 0.5) * w, -0.4), f"{p} bar")
    for j, t in enumerate(TEMPS):
        c.text((-0.2, (j + 0.5) * h), f"{t} K", pos="left")
