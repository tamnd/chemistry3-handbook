"""S13, Chapter 9, fig:mos-number-is-a-charge. Three neighbours: the cell of the table, and the plus charges in the nucleus."""

from _s13 import page, places, proton, tile

from chb.figlib import FULL, figure

THREE = (("C", 6, "nonmetal"), ("N", 7, "nonmetal"), ("O", 8, "nonmetal"))


@figure("s13-09-number-is-a-charge", size=(FULL, 1.95), kind="drawing",
        alt="Three cells of the table with the numbers 6, 7 and 8 for carbon, nitrogen and oxygen. Under each cell stands a nucleus with as many plus charges: 6, 7 and 8. Between the nuclei the words: one more plus.")
def three(c):
    page(c, FULL, 1.95)
    part = 2.54 * FULL / 3
    for k, (s, z, kind) in enumerate(THREE):
        x = part * (k + 0.5)
        tile(c, x - 0.75, 3.05, s, kind, str(z), "", 1.5, 1.65)
        c.segment((x, 2.95), (x, 2.15), color="muted", width=0.8, dash="dashed")
        for u, v in places(z, 0.24):
            proton(c, x + u, 1.35 + v, 0.24)
        c.label((x, 0.35), rf"+{z}", pos="center")
        if k:
            m = x - part / 2
            c.arrow((m - 1.0, 1.35), (m + 1.0, 1.35), color="ink", width=0.9)
            c.text((m, 1.42), "one more plus", pos="above", gap=2)
