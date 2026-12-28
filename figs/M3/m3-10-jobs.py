"""M3, Chapter 10, Sections 6 and 7 and the summary: a coat on a blade, a store that melts, the sheet of the lab, and three questions that meet."""

from _m3_10 import *

TEAL = "#0F6868"


@figure("m3-10-coat-of-a-blade", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A wall in cross-section between hot gas at the left and cool air at the right. A thin coat of ceramic lies on a thick layer of metal. The line of the temperature falls steeply by 250 kelvins through the coat and gently through the metal.")
def coat(c):
    page(c, FULL, 2.45)
    y0, y1 = 0.95, 5.3
    rect(c, 3.4, y0, 5.2, y1, colour=CERAMIC, fill=tint(CERAMIC, 0.72), layer=BACK)
    rect(c, 5.2, y0, 9.6, y1, colour=METAL, fill=tint(METAL, 0.72), layer=BACK)
    words(c, 4.3, 5.7, "coat", colour=CERAMIC)
    words(c, 7.4, 5.7, "metal", colour=METAL)
    words(c, 1.6, 5.7, "hot gas", colour=WARM)
    words(c, 11.5, 5.7, "cool air", colour=COLD)
    # the metal has 20 times the conductivity of the coat, and 0.25 mm of coat are drawn as 1.8 cm, 2 mm of metal as 4.4 cm
    pts = [(0.4, 5.05), (2.6, 5.0), (3.0, 4.85), (3.4, 4.5), (5.2, 2.65), (9.6, 1.95), (10.0, 1.5), (10.5, 1.25), (13.0, 1.2)]
    c.path(pts, color=WARM, width=2.4, layer=MARK)
    c.segment((3.4, 4.5), (3.0, 4.5), color=GREY, width=0.8)
    c.path([(5.6, 4.5), (5.6, 2.65)], arrow="<->", color="ink", width=1.2, layer=MARK)
    c.segment((3.4, 4.5), (5.7, 4.5), color=GREY, width=0.8, dash="dashed")
    words(c, 5.8, 3.6, "250 K", pos="right", gap=0)
    words(c, 4.3, 0.55, "0.25 mm")
    words(c, 1.6, 0.55, "temperature:")
    c.segment((2.75, 0.55), (3.15, 0.55), color=WARM, width=2.4)
    says(c, 13.35, 0.35, "model")


@figure("m3-10-store-that-melts", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The heat taken up by one gram in joules against the temperature from 10 to 50 degrees. The line of water rises evenly to 167. The line of the wax rises slowly to 36 at 28 degrees, goes straight up by 242 at this temperature, and rises slowly again to 322.")
def store(c):
    page(c, FULL, 2.6)
    at = plot(c, (1.3, 1.25, 9.6, 5.75), (10, 50), (0, 350), (10, 20, 30, 40, 50), (0, 100, 200, 300), "temperature in °C", "heat in J for one gram")
    line(c, at, [(10, 0), (50, 4.18 * 40)], colour=PULL, width=2.2)
    line(c, at, [(10, 0), (28, 36), (28, 278), (50, 322)], colour=CERAMIC, width=2.4)
    words(c, 9.9, at(0, 322)[1], "octadecane, a wax", pos="right", gap=0, colour=CERAMIC)
    words(c, 9.9, at(0, 167)[1], "water", pos="right", gap=0, colour=PULL)
    x, y = at(28, 190)
    words(c, x - 0.2, y, ["it melts at 28 °C", "and takes 242 J"], pos="left", gap=0, colour=CERAMIC)
    says(c, 13.35, 0.3, "computed from measured numbers")


@figure("m3-10-lab-handle-on-paper", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="An empty sheet with a grid: the way from the pan from 0 to 150 millimetres and the temperature from 20 to 180 degrees. The curve of copper is drawn and falls from 180 to about 110 degrees. A line at 43 degrees is the limit for a hand, and a line at 110 millimetres shows where the hand begins.")
def sheet(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.3, 1.5, 12.6, 7.35), (0, 150), (20, 180), range(0, 151, 10), range(20, 181, 20), "way from the pan in mm", "temperature in °C", grid=True, tick=lambda v: str(v) if v % 50 == 0 else "")
    curve(c, at, lambda x: 20 + 160 * math.exp(-x / decay(401)), 0, 150, colour=COPPER, width=2.4)
    words(c, at(60, 0)[0], at(0, 158)[1], "copper", pos="right", colour=COPPER)
    c.segment(at(0, 43), at(150, 43), color=WRONG, width=1.6, dash="dashed")
    words(c, at(3, 0)[0], at(0, 34)[1], "43 °C, the limit", pos="right", gap=0, colour=WRONG)
    c.segment(at(110, 20), at(110, 180), color=TEAL, width=1.4, dash="dashed")
    words(c, at(112, 0)[0], at(0, 170)[1], "the hand begins", pos="right", gap=0, colour=TEAL)
    says(c, 13.35, 0.2, "computed, for a rod without an end")


@figure("m3-10-summary-heat", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three boxes in a row: hold, lead and grow, each with its number and unit. Between hold and lead: how fast a wall evens out. Between lead and grow: the base of a chip. Below, three results: a handle has a length, a sudden cooling can break a glass, and a leg between warm and cold gives a voltage.")
def summary(c):
    page(c, FULL, 2.75)
    boxes = ((0.2, "hold", "J/(g K)", COLD), (4.95, "lead", "W/(m K)", WARM), (9.7, "grow", "1/K", TEAL))
    for x, t, unit, col in boxes:
        c.rounded_rect(x, 5.35, x + 3.55, 6.75, 0.15, color=col, width=1.4, fill=tint(col, 0.88))
        words(c, x + 1.78, 6.35, r"\textbf{" + t + "}", colour=col)
        words(c, x + 1.78, 5.75, unit)
    low = ((0.2, ["a wall evens out:", "$D_\\mathrm{th} = \\lambda_\\mathrm{th}/(\\rho c)$"]), (4.95, ["a handle:", "$\\ell = \\sqrt{\\lambda_\\mathrm{th}A/(hu)}$"]), (9.7, ["held back:", "$\\sigma = E\\alpha_\\mathrm{L}\\Delta T$"]))
    for x, t in low:
        panel(c, x, 2.85, x + 3.55, 4.35)
        words(c, x + 1.78, 3.6, t, line=0.62)
    for a, b in ((1.98, 1.98), (5.6, 2.9), (6.73, 6.73), (11.48, 11.48)):
        c.path([(a, 5.3), (b, 4.42)], arrow="->", color=GREY, width=1.3)
    end = ((0.2, "a jump of temperature", ["warm inside, cold skin:", "a brittle solid can break"], ((1.98, 3.2), (11.1, 4.6))), (7.15, "a leg between warm and cold", ["lead the current, not the heat:", "$zT = \\alpha_\\mathrm{S}^2\\kappa T/\\lambda_\\mathrm{th}$"], ((7.4, 9.0),)))
    for x, t, rows, ways in end:
        c.rounded_rect(x, 0.2, x + 6.1, 2.0, 0.15, color=LINE, width=1.1, fill="#ffffff")
        words(c, x + 3.05, 1.68, r"\textbf{" + t + "}")
        words(c, x + 3.05, 0.86, rows, line=0.52)
        for a, b in ways:
            c.path([(a, 2.8), (b, 2.06)], arrow="->", color=GREY, width=1.3)
