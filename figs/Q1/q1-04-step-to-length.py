"""Q1, Chapter 4, fig:vib-step-to-length. The first line of CO, the moment of inertia, the two masses, and the length of the bond."""

from _q1_04 import FULL, GREY, HBAR, INK, KINETIC, LINES, MASS, TOTAL, U, WALL, atom, math, np, page, text

from chb.figlib import figure

COLOURS = "real"
H = 2.5
INERTIA = HBAR / (2 * math.pi * LINES[0][1] * 1e6)
MR = MASS["C"] * MASS["O"] / (MASS["C"] + MASS["O"]) * U
R = 1e12 * math.sqrt(INERTIA / MR)
assert round(INERTIA * 1e46, 3) == 1.456 and round(R, 2) == 113.09 and round(MASS["O"], 3) == 15.995


@figure("q1-04-step-to-length", size=(FULL, H), kind="drawing",
        alt="Three pictures with arrows between them. First two lines of a spectrum, 115.27 gigahertz apart. Then a molecule of carbon and oxygen that turns, with its moment of inertia, 1.456 times ten to the minus 46 kilogram "
            "square metre, and the masses 12 and 15.995 that are looked up. Last the same molecule at a ruler, 113.09 picometres long.")
def flow(c):
    page(c, FULL, H)
    c.path([(0.4, 2.0), (3.3, 2.0)], color=INK, width=0.8, arrow="->")
    for x, h in ((1.0, 1.0), (2.5, 1.7)):
        c.segment((x, 2.0), (x, 2.0 + h), color=TOTAL, width=2.4)
    c.arrow((1.0, 4.05), (2.5, 4.05), color=KINETIC, width=1.2, both=True)
    text(c, 1.75, 4.05, "115.27 GHz", KINETIC, "above", gap=4)
    text(c, 1.75, 1.35, "step in the", INK)
    text(c, 1.75, 0.9, "spectrum", INK)
    c.arrow((3.7, 3.0), (4.6, 3.0), color=GREY, width=1.8)
    x, y = 6.5, 3.15
    a = math.radians(32)
    p, q = (x - 0.75 * math.cos(a), y - 0.75 * math.sin(a)), (x + 0.55 * math.cos(a), y + 0.55 * math.sin(a))
    c.segment(p, q, color=INK, width=2.6)
    atom(c, *p, 0.34, "C", name=True)
    atom(c, *q, 0.34, "O", name=True)
    for s in (0.0, math.pi):
        c.path([(x + 1.25 * math.cos(t + s), y + 1.25 * math.sin(t + s)) for t in np.linspace(1.0, 2.6, 40)], color=KINETIC, width=1.2, arrow="->")
    text(c, x, 1.35, "moment of inertia", INK)
    text(c, x, 0.8, r"$1.456 \times 10^{-46}\ \mathrm{kg\,m^2}$", INK)
    text(c, x, 5.75, "two masses, looked up:", WALL)
    text(c, x, 5.3, "12 u and 15.995 u", WALL)
    c.path([(8.35, 5.5), (9.0, 5.5), (9.0, 3.3)], color=WALL, width=1.0, arrow="->")
    c.arrow((8.4, 3.0), (9.6, 3.0), color=GREY, width=1.8)
    x0, x1, y = 10.45, 12.45, 3.4
    c.segment((x0, y), (x1, y), color=INK, width=2.6)
    atom(c, x0, y, 0.42, "C", name=True)
    atom(c, x1, y, 0.42, "O", name=True)
    for u in (x0, x1):
        c.segment((u, y - 0.5), (u, 2.2), color=GREY, width=0.5, dash="dashed")
    c.arrow((x0, 2.35), (x1, 2.35), color=KINETIC, width=1.2, both=True)
    text(c, (x0 + x1) / 2, 2.35, "113.09 pm", KINETIC, "below", gap=4)
    text(c, (x0 + x1) / 2, 0.9, "length of the bond", INK)
