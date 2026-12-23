"""A1, Chapter 10, fig:bee-stray. Light through a sample and light that goes round it, for a clear and for a dark sample."""

from _a1_10 import ANALYTE, STRUT, TEA, W, WRONG, beam, cell, page, seen, stray

from chb.figlib import FULL, figure

COLOURS = "real"
S = 0.01
ROWS = ((5.2, 0.3, "0.30", "0.30"), (1.9, 3.0, "3", "1.96"))
for _, a, _, read in ROWS:
    assert f"{stray(a, S):.2f}" == read, stray(a, S)


@figure("a1-10-stray-light-path", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two rows. Light goes through a sample to a detector, and a thin line of light goes round the sample. With a clear sample of 0.30 the instrument reads 0.30. With a dark "
            "sample of 3 no light comes through, only the thin line arrives, and the instrument reads 1.96.")
def path(c):
    page(c, FULL, 2.9)
    c.text((4.7, 6.95), STRUT + "true", color="mutedtext")
    c.text((11.9, 6.95), STRUT + "reading", color="mutedtext")
    for y, a, true, read in ROWS:
        beam(c, 0.8, 3.7, y, 1.1)
        c.circle((0.62, y), 0.42, fill="#F7D154", color="#A9790A", width=0.9)
        cell(c, 3.7, y - 1.0, 2.0, 2.0, seen(TEA, a / TEA[1]), 0.95)
        c.text((4.7, y), STRUT + true, color="ink" if a < 1 else "#FFFFFF")
        if a < 1:
            beam(c, 5.7, 9.4, y, 1.1 * 10 ** -a)
        c.path([(0.95, y + 0.3), (3.2, y + 1.35), (6.2, y + 1.35), (9.35, y + 0.35)], color=WRONG, width=1.5, arrow="->")
        c.polygon([(9.4, y - 0.75), (10.2, y - 0.75), (10.2, y + 0.75), (9.4, y + 0.75)], fill="#C6D3DF", color="#5B6472", width=1.0)
        c.arrow((10.3, y), (11.1, y), color="muted", width=1.0)
        c.text((11.9, y), STRUT + read, color=ANALYTE if a < 1 else WRONG)
    c.text((6.9, 6.75), STRUT + r"stray light, 1\,\%", pos="right", color=WRONG)
    c.text((9.8, 0.6), STRUT + "detector", color="mutedtext")
    c.text((0.1, 0.6), STRUT + "lamp", pos="right", color="mutedtext")
