"""B2, Chapter 10, fig:rsp-check-stations. Four trays and four doors."""

from _b2_10 import LABEL, cyt, machine, page, say, tray
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-check-stations", size=(FULL, H), kind="drawing",
        alt="Above, four full trays in a mixed order: a square with the name QH2, a round red one with the name cytochrome c, a round one with the "
            "name NADH and a square one with the name FADH2. Below, four machines with a door each, Complex I, II, III and IV. Between them stands a "
            "question mark.")
def draw(c):
    page(c, FULL, H)
    xs = (1.95, 5.15, 8.35, 11.55)
    tray(c, xs[0], 5.3, True, True, 0.45, "")
    cyt(c, xs[1], 5.3, True, 0.45)
    tray(c, xs[2], 5.3, True, False, 0.45, "")
    tray(c, xs[3], 5.3, True, True, 0.45, "")
    for x, t in zip(xs, (r"$\mathrm{QH_2}$", r"cytochrome \textit{c}", "NADH", r"$\mathrm{FADH_2}$"), strict=True):
        say(c, x, 4.5, t)
    for x, t in zip(xs, ("Complex I", "Complex II", "Complex III", "Complex IV"), strict=True):
        machine(c, x - 1.15, 0.45, x + 1.15, 2.65)
        c.rounded_rect(x - 0.4, 0.47, x + 0.4, 1.7, 0.05, fill="white", color="#475569", width=1.2)
        c.circle((x + 0.25, 1.05), 0.05, fill="#475569", color="#475569")
        say(c, x, 2.2, t)
    say(c, 6.75, 3.55, "which tray goes to which door?", color=LABEL)
