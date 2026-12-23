"""Q1, Chapter 4, fig:vib-three-views-vibration. Hydrogen chloride takes in infrared light of 3.46 micrometres: the tube, the two atoms, and one step of the ladder."""

from _q1_04 import GREY, INK, KINETIC, TOTAL, atom, first, math, np, rungs, text, tint

from chb.figlib import figure
from chb.figlib import physics as pl
from chb.figlib.particles import three_views

COLOURS = "real"
H = 2.4
assert round(1e4 / first("HCl"), 2) == 3.46


@figure("q1-04-three-views-vibration", size=(5.3, H), kind="three-views", panels=3,
        alt="Three views. What you see: three beams go into a glass tube with gas, and only two come out. What the particles do: a hydrogen and a chlorine atom on a spring, first with a small swing and below with a wide one. "
            "What the symbols say: a ladder with equal steps and an arrow from v = 0 to v = 1, 2886 per centimetre.")
def views(see, do, symbols):
    three_views(see, do, symbols, height=9.0)
    see.rounded_rect(2.6, 2.7, 7.4, 6.6, 0.5, color=GREY, fill=tint(GREY, 0.93), width=1.1)
    text(see, 5, 7.35, "HCl gas", INK)
    for k, col in enumerate(("#7F1D1D", "#C2410C", "#A16207")):
        y = 5.7 - 1.05 * k
        see.arrow((0.4, y), (2.4, y), color=col, width=1.6)
        see.path([(2.6, y), (5.0 if k == 1 else 7.4, y)], color=tint(col, 0.45), width=1.0, dash="dashed")
        if k != 1:
            see.arrow((7.6, y), (9.6, y), color=col, width=1.6)
    see.circle((5.0, 4.65), 0.2, n=30, color="#C2410C", fill="#C2410C")
    text(see, 5, 1.7, "one kind of infrared", INK)
    text(see, 5, 0.8, "light is missing", INK)
    for y, swing, words in ((6.6, 0.45, "$v = 0$"), (3.0, 1.15, "$v = 1$")):
        pl.spring(do, (3.1, y), (7.0, y), coils=6, width=0.8)
        atom(do, 2.6, y, 1.05, "Cl", name=True)
        atom(do, 7.0, y, 0.62, "H", name=True)
        do.arrow((7.0 - swing, y - 1.15), (7.0 + swing, y - 1.15), color=KINETIC, width=1.3, both=True)
        text(do, 5, y + 1.35, words, INK)
    ys = [1.2 + 2.0 * (v + 0.5) for v in range(4)]
    para = lambda y: 1.35 * math.sqrt((y - 1.2) / 2.0)
    symbols.path([(3.7 + s * para(y), y) for s, y in [(-1, y) for y in np.linspace(8.6, 1.2, 60)] + [(1, y) for y in np.linspace(1.2, 8.6, 60)]], color=GREY, width=0.9)
    for v, y in enumerate(ys):
        rungs(symbols, 3.7 - para(y), 3.7 + para(y), [y], color=TOTAL, width=1.6)
        text(symbols, 6.35 if v > 1 else 5.6, y, str(v), INK, "right", gap=1)
    symbols.arrow((3.7, ys[0]), (3.7, ys[1]), color=KINETIC, width=1.6)
    text(symbols, 6.4, (ys[0] + ys[1]) / 2, "2886 cm⁻¹", KINETIC, "right", gap=0)
