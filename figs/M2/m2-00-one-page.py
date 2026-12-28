"""M2, Four ideas from other volumes, fig:m2-one-page. The ladder of heats, the split of the d levels, the line between two solids, the price of an energy."""

import math

from _m2_00 import FULL, GREY, ONE, RIGHT, THREE, TWO, WRONG, figure, page, tint, words

H, W, T = 3.5, 6.5, 4.15
IONS, GAIN, FORM = 609.4, -233.1, 411.2                    # kJ/mol, Volume I1, @sec:cyc-one-ladder
LATT = IONS + GAIN + FORM
assert round(LATT, 1) == 787.5
R = 8.314462


def frame(c, x, y, n, head):
    c.rounded_rect(x, y, x + W, y + T, 0.12, color="light", width=0.9, fill="#ffffff")
    words(c, x + 0.2, y + T - 0.3, f"{n}  {head}", pos="right", colour=ONE)


def axes(c, x, y, w, h, across, up):
    c.arrow((x, y), (x + w, y), color="ink", width=0.9)
    c.arrow((x, y), (x, y + h), color="ink", width=0.9)
    words(c, x + w, y - 0.25, across, GREY, "left")
    words(c, x + 0.1, y + h + 0.02, up, GREY, "right")


@figure("m2-00-one-page", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four panels. 1, a ladder of heats for salt: from the crystal up 411.2 to the elements, up 609.4 to sodium ions with chlorine, down 233.1 to the ions in the gas, and one long step of 787.5 down to the crystal. "
            "2, five d levels: between six neighbours three are low and two are high; between four neighbours two are low and three are high, and the gap is smaller. "
            "3, a map of temperature and pressure with one straight line that rises; above it the small form is stable, below it the form with more entropy. "
            "4, curves of the share that pays an energy, against temperature, for 10, 20 and 50 kilojoules per mole: a higher price gives a much smaller share.")
def four(c):
    page(c, FULL, H)
    a, b, p, q = (0.1, 4.55), (6.85, 4.55), (0.1, 0.2), (6.85, 0.2)

    frame(c, *a, 1, "A ladder of heats, kJ/mol")
    k, y0 = 2.5 / (IONS + FORM), a[1] + 0.4
    y = {"salt": y0, "elements": y0 + k * FORM, "top": y0 + k * (FORM + IONS), "ions": y0 + k * LATT}
    for x0, x1, h in ((a[0] + 0.3, a[0] + 6.2, y["salt"]), (a[0] + 0.3, a[0] + 2.3, y["elements"]), (a[0] + 0.3, a[0] + 4.3, y["top"]), (a[0] + 3.0, a[0] + 6.2, y["ions"])):
        c.segment((x0, h), (x1, h), color="ink", width=1.4)
    for x, u, v, say, ink, side in ((a[0] + 0.7, "salt", "elements", "411.2", TWO, "right"), (a[0] + 0.7, "elements", "top", "609.4", TWO, "right"), (a[0] + 3.6, "top", "ions", "−233.1", ONE, "left"),
                                    (a[0] + 5.1, "ions", "salt", "787.5", WRONG, "left")):
        c.arrow((x, y[u]), (x, y[v]), color=ink, width=1.6)
        words(c, x + (0.15 if side == "right" else -0.15), (y[u] + y[v]) / 2, say, ink, side)
    words(c, a[0] + 2.35, y["elements"], "elements", pos="right")
    words(c, a[0] + 6.2, y["ions"] + 0.25, "ions in the gas", pos="left")
    words(c, a[0] + 6.2, y["salt"] + 0.25, "salt", pos="left")

    frame(c, *b, 2, "Five d levels between neighbours")
    mid = b[1] + 2.05
    for x, low, high, gap, say in ((b[0] + 1.7, 3, 2, 1.8, "six neighbours"), (b[0] + 4.8, 2, 3, 0.8, "four neighbours")):
        lo, hi = mid - gap * high / 5, mid + gap * low / 5
        for n, h in ((low, lo), (high, hi)):
            for i in range(n):
                m = x + 0.6 * (i - (n - 1) / 2)
                c.segment((m - 0.23, h), (m + 0.23, h), color=THREE if h == lo else TWO, width=2.4)
        c.segment((x - 1.25, mid), (x + 1.25, mid), color=GREY, width=0.7, dash="dashed")
        c.segment((x + 1.1, lo), (x + 1.1, hi), color="ink", width=1.0)
        words(c, x, b[1] + 0.4, say)
    words(c, b[0] + 3.25, mid + 1.05, "2 up", TWO)
    words(c, b[0] + 3.25, mid - 1.05, "3 down", THREE)

    frame(c, *p, 3, "A line between two solids")
    x0, y1 = p[0] + 0.6, p[1] + 0.65
    axes(c, x0, y1, 5.5, 2.75, "temperature", "pressure")
    c.polygon([(x0 + 0.02, y1 + 0.5), (x0 + 4.9, y1 + 2.35), (x0 + 0.02, y1 + 2.35)], fill=tint(ONE, 0.88), color=None)
    c.polygon([(x0 + 0.02, y1 + 0.5), (x0 + 4.9, y1 + 2.35), (x0 + 4.9, y1 + 0.02), (x0 + 0.02, y1 + 0.02)], fill=tint(TWO, 0.88), color=None)
    c.segment((x0, y1 + 0.5), (x0 + 4.9, y1 + 2.35), color="ink", width=1.8)
    words(c, x0 + 1.35, y1 + 1.8, "the smaller form", ONE)
    words(c, x0 + 2.95, y1 + 0.5, "the one with more entropy", TWO)

    frame(c, *q, 4, "The share that can pay")
    x0, y1, w, h = q[0] + 0.8, q[1] + 0.65, 5.3, 2.75
    axes(c, x0, y1, w, h, "T, K", "")
    top, lo, hi = 0.35, 200, 1200
    for e, ink, at in ((10, TWO, 0), (20, RIGHT, 0), (50, ONE, 0)):
        pts = [(x0 + (w - 0.5) * (t - lo) / (hi - lo), y1 + 2.3 * math.exp(-1000 * e / (R * t)) / top) for t in range(lo, 1001, 10)]
        c.path(pts, color=ink, width=1.8)
        words(c, pts[-1][0] + 0.12, pts[-1][1] + (0.12 if e == 50 else 0), f"{e} kJ", ink, "right")
    for t in (400, 600, 800, 1000):
        x = x0 + (w - 0.5) * (t - lo) / (hi - lo)
        c.segment((x, y1), (x, y1 + 0.1), color="ink", width=0.8)
        words(c, x, y1 - 0.25, str(t), GREY)
    for s in (0.1, 0.2, 0.3):
        c.segment((x0, y1 + 2.3 * s / top), (x0 + 0.1, y1 + 2.3 * s / top), color="ink", width=0.8)
        words(c, x0 - 0.1, y1 + 2.3 * s / top, f"{s:.1f}", GREY, "left")
