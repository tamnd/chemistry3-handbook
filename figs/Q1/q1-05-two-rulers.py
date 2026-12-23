"""Q1, Chapter 5, fig:hat-two-rulers. Lengths in pm and bohr, energies in eV and hartree, each pair with one common line."""

from _q1_05 import A0, FULL, HARTREE, INK, KINETIC, POTENTIAL, page, text

from chb.figlib import figure

H = 2.6
LEFT, RIGHT = 1.5, 11.4


def pair(c, y, far, up, step_up, down, step_down, one, marks):
    """Two scales on one line: `far` is the end in the upper unit, `one` the size of the lower unit in the upper one."""
    at = lambda v: LEFT + (RIGHT - LEFT) * v / far
    c.segment((LEFT, y), (RIGHT + 0.25, y), color=INK, width=1.0)
    k = 0
    while k * step_up <= far + 1e-9:
        x = at(k * step_up)
        c.segment((x, y), (x, y + 0.2), color=POTENTIAL, width=0.9)
        text(c, x, y + 0.42, f"{k * step_up:g}", POTENTIAL, gap=0)
        k += 1
    k = 0
    while k * step_down * one <= far + 1e-9:
        x = at(k * step_down * one)
        c.segment((x, y), (x, y - 0.2), color=KINETIC, width=0.9)
        text(c, x, y - 0.42, f"{k * step_down:g}", KINETIC, gap=0)
        k += 1
    text(c, 0.1, y + 0.42, up, POTENTIAL, "right", gap=0, size="small")
    text(c, 0.1, y - 0.42, down, KINETIC, "right", gap=0, size="small")
    for v, words in marks:
        c.point((at(v), y), color=INK, r=2.3)
        text(c, at(v), y + 1.02, words, INK, gap=0)


assert round(1.401 * A0, 1) == 74.1 and round(0.1745 * HARTREE, 2) == 4.75


@figure("q1-05-two-rulers", size=(FULL, H), kind="drawing",
        alt="Two lines with a scale on each side. The first: picometres from 0 to 300 above and bohr from 0 to 5 below, with marks at 74 picometres, the bond of H2, and at 154 picometres, a bond between two carbon atoms. The second: electronvolts from 0 to 30 above and "
            "hartree from 0 to 1 below, with marks at 4.75, the bond of H2, and 13.6, the price of the electron of hydrogen.")
def rulers(c):
    page(c, FULL, H)
    pair(c, 4.75, 300, "pm", 50, "bohr", 1, A0, ((74.1, r"the bond of $\mathrm{H_2}$"), (154, "a bond C-C")))
    pair(c, 1.35, 30, "eV", 5, "hartree", 0.2, HARTREE, ((4.75, r"the bond of $\mathrm{H_2}$"), (HARTREE / 2, "the electron of H")))
