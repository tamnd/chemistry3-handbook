"""I2, Chapter 8, fig:mlo-summary. The whole chapter on one ladder."""

from _i2_08 import AIMS, BETWEEN, FLOOR, KINDS, ladder, page, span
from chb.figlib import FULL, figure


@figure("i2-08-summary-diagram", size=(FULL, 3.5), aspect="auto", kind="energy-profile",
        alt="A ladder in the middle with six low full levels, t2g and e g star. Left words: twelve electrons of the ligands fill the floor; the d electrons of the metal come on top. Right: a pi donor pushes t2g up and makes the gap small, "
            "as fluoride; a pi acceptor pulls t2g down and makes it large, as cyanide and carbon monoxide; the overlap along the bond pushes e g star up by three e sigma.")
def summary_diagram(c):
    page(c, FULL, 3.5)
    x, y, k = 5.9, 0.75, 1.95
    high = ladder(c, x, y, 15, k=k, floors=range(5), w=0.5, side=0.4)
    c.rounded_rect(x - 1.15, y - 0.3, x + 1.7, high[2] + 0.55, 0.12, color=FLOOR, width=0.9)
    c.text((x - 1.35, high[1] + 0.25), r"\strut 12 electrons", pos="left", gap=0, color=FLOOR)
    c.text((x - 1.35, high[1] - 0.25), r"\strut of the ligands", pos="left", gap=0, color=FLOOR)
    c.text((x - 1.9, high[3] + 0.25), r"\strut electrons", pos="left", gap=0, color=BETWEEN)
    c.text((x - 1.9, high[3] - 0.25), r"\strut of the metal", pos="left", gap=0, color=BETWEEN)
    span(c, x - 1.2, high[3], high[4], r"\Delta_\mathrm{o} = 3e_\sigma - 4e_\pi", side="left")
    a = x + 1.75
    c.arrow((a, high[3]), (a, high[3] + 0.85), color=KINDS["donor"], width=1.8)
    c.arrow((a, high[3]), (a, high[3] - 0.85), color=KINDS["acceptor"], width=1.8)
    c.text((a + 0.25, high[3] + 0.8), r"\strut $\pi$ donor: up, small gap", pos="right", gap=0, color=KINDS["donor"])
    c.text((a + 0.25, high[3] + 0.32), r"\strut $\mathrm{I^-}$, $\mathrm{Br^-}$, $\mathrm{Cl^-}$, $\mathrm{F^-}$", pos="right", gap=0, color="muted")
    c.text((a + 0.25, high[3] - 0.4), r"\strut $\pi$ acceptor: down, large gap", pos="right", gap=0, color=KINDS["acceptor"])
    c.text((a + 0.25, high[3] - 0.88), r"\strut $\mathrm{CN^-}$, $\mathrm{CO}$", pos="right", gap=0, color="muted")
    c.text((a + 0.25, high[4] + 0.25), r"\strut a node against each ligand:", pos="right", gap=0, color=AIMS)
    c.text((a + 0.25, high[4] - 0.25), r"\strut pushed up", pos="right", gap=0, color=AIMS)
