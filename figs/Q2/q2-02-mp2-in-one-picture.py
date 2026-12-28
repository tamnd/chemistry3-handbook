"""Q2, Chapter 2, fig:lev-mp2. Many small corrections, each a tie squared over a gap. The numbers are an example."""
from _q2_02 import FULL, INK, STRUT, WAVE, bar, electron, figure, lines, num, page

LIFTS = ((0.05, 1.0), (0.04, 1.6), (0.06, 2.0), (0.03, 2.4))          # tie and gap in hartree


@figure("q2-02-mp2-in-one-picture", size=(FULL, 3.2), kind="drawing",
        alt="Four lifts of a pair side by side. Each has a lower level, an empty upper level and an arrow for the gap between them, with the numbers of the tie and the gap. Under each a red bar hangs down, as long "
            "as the tie squared over the gap: 2.5, 1.0, 1.8 and 0.4 thousandths of a hartree. On the right the four bars hang under each other, together 5.7.")
def sums(c):
    page(c, FULL, 3.2)
    bring = [t * t / g * 1000 for t, g in LIFTS]
    assert [round(b, 1) for b in bring] == [2.5, 1.0, 1.8, 0.4]
    top, k = 3.05, 0.42
    lines(c, 0.05, 4.95, "lift", pos="right", color="muted")
    lines(c, 0.05, top - 0.3, "brings", pos="right", color="muted")
    y = top
    for i, ((t, g), b) in enumerate(zip(LIFTS, bring, strict=True)):
        x = 2.0 + 2.3 * i
        c.segment((x - 0.55, 4.2), (x + 0.55, 4.2), color=INK, width=1.6)
        c.segment((x - 0.55, 4.2 + 1.05 * g), (x + 0.55, 4.2 + 1.05 * g), color="muted", width=1.6)
        for s in (0, 1):
            electron(c, x - 0.35 + 0.22 * s, 4.2 + 1.05 * g, s == 0, WAVE, h=0.2)
        c.arrow((x + 0.3, 4.27), (x + 0.3, 4.13 + 1.05 * g), color="muted", width=0.8)
        c.text((x + 0.38, 4.2 + 0.52 * g), num(g, 1), pos="right", gap=0, color="muted", size="small")
        c.text((x, 3.75), STRUT + "tie " + num(t), size="small")
        bar(c, x - 0.4, top - k * b, x + 0.4, top, WAVE)
        c.text((x, top - k * b - 0.28), STRUT + num(-b, 1), color=WAVE)
        bar(c, 11.7, y - k * b, 12.6, y, WAVE)
        y -= k * b
        c.text((x + 1.15, top - 0.45), "+" if i < 3 else "=")
    c.segment((1.3, top), (12.9, top), color="muted", width=0.8)
    c.text((12.15, y - 0.28), STRUT + num(-round(sum(bring), 1), 1), color=WAVE)
    c.text((12.15, top + 0.35), STRUT + "MP2", color=WAVE)
    c.text((6.0, 0.25), STRUT + "in thousandths of a hartree", color="muted", size="small")
