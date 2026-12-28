"""Q2, Chapter 6, fig:ens-shares. Flight, turning and shaking as parts of one bar for six gases."""

from _q2_06 import FLY, FULL, GREY, SHAKE, SMALL, TURN, figure, key, lifted, page, part, words
from _q2_06_gases import SIX, climb

H = 3.1
NAMES = ("water", "methane", "nitrogen", "CO", r"CO$_2$", "ethane")
SUMS = [climb(s) for s in SIX]
assert [f"{s['S']:.0f}" for s in SUMS] == ["189", "186", "192", "198", "214", "228"], SUMS


@figure("q2-06-shares-of-entropy", size=(FULL, H), kind="graph",
        alt="Six bars in three parts, flight, turning and shaking, in joules per kelvin and mole. Water 145, 44 and almost nothing. Methane 143, 42 and 0.4. Nitrogen 150, 41 and nothing. Carbon monoxide 150, 47 and nothing. "
            "Carbon dioxide 156, 55 and 3. Ethane 151, 68 and 9.")
def f(c):
    page(c, H)
    k = 10.4 / 250
    for i, (name, s) in enumerate(zip(NAMES, SUMS, strict=True)):
        y, x = 6.0 - 0.82 * i, 1.9
        words(c, 1.75, y, name, pos="left")
        for v, color in ((s["fly"], FLY), (s["turn"], TURN), (s["shake"], SHAKE)):
            if k * v > 0.03:
                part(c, x, y - 0.27, x + k * v, y + 0.27, color)
            if k * v > 0.9:
                lifted(c, x + k * v / 2, y, f"{v:.0f}", color=color, w=0.32)
            x += k * v
        words(c, x + 0.12, y, f"{s['S']:.0f}", pos="right", size=SMALL)
    key(c, 2.4, 7.0, (("flight", FLY), ("turning", TURN), ("shaking", SHAKE)), step=3.2)
    c.segment((1.9, 1.45), (12.6, 1.45), width=0.9)
    for v in range(0, 251, 50):
        c.segment((1.9 + k * v, 1.45), (1.9 + k * v, 1.35), width=0.8)
        words(c, 1.9 + k * v, 1.1, str(v), size=SMALL)
    words(c, 6.73, 0.45, "entropy in J/(mol K) at 298.15 K and 1 bar, from measured constants and bands", size=SMALL, color=GREY)
