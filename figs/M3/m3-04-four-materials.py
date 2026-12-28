"""M3, Chapter 4, section 3. A steel, a glass, a polyethylene and a rubber, each on its own axes."""

# names
from _m3 import CERAMIC, METAL, POLYMER, dot, line, page, plot, words
from _m3_04 import GLASS_E, bars, program

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.6


@figure("m3-04-four-materials", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four small graphs of stress against strain, each with its own scale. Steel 4130, measured: up to 452 megapascals and 34 percent, area 144 megajoules for each cubic metre. Window glass, model: a straight line to 41 megapascals and 0.06 percent, area 0.012. Polyethylene, measured: a first top at 10 megapascals, a long flat part and a climb to 17 megapascals at 499 percent, area 56. Rubber, measured: a soft start and a climb to 4.5 megapascals at 625 percent, area 9.7.")
def four(c):
    page(c, FULL, H)
    soft_solids = program("soft-solids").curves()
    steel = [(100 * e, s) for e, s in bars()["steel-4130-1"]]
    glass = [(0, 0), (100 * 41 / GLASS_E, 41)]
    plastic, rubber = [[(100 * e, s) for e, s in soft_solids[k]] for k in ("polyethylene-1", "rubber")]
    cards4 = (("steel 4130", steel, METAL, 40, 500, (0, 20, 40), (0, 250, 500), "144 MJ/m$^3$", "measured"),
              ("window glass", glass, CERAMIC, 0.08, 50, (0, 0.04, 0.08), (0, 25, 50), "0.012 MJ/m$^3$", "model"),
              ("polyethylene", plastic, POLYMER, 600, 20, (0, 300, 600), (0, 10, 20), "56 MJ/m$^3$", "measured"),
              ("rubber", rubber, POLYMER, 700, 5, (0, 350, 700), (0, 2.5, 5), "9.7 MJ/m$^3$", "measured"))
    for k, (name, pts, colour, xm, ym, xt, yt, work, what) in enumerate(cards4):
        x, y = 1.5 + 6.7 * (k % 2), 5.75 - 4.3 * (k // 2)
        at = plot(c, (x, y, x + 4.7, y + 2.3), (0, xm), (0, ym), xt, yt, "strain in percent", "MPa", drop=0.72)
        c.path([at(0, 0), *[at(u, v) for u, v in pts], at(pts[-1][0], 0)], closed=True, color=None, width=0, fill=tint(colour, 0.8), layer=FILL)
        line(c, at, pts, colour=colour, width=2.0, dash="dashed" if what == "model" else "solid")
        if name == "rubber":
            for u, v in pts:
                dot(c, *at(u, v), colour=colour, r=0.06)
        words(c, x + 0.95, y + 2.88, rf"\textbf{{{name}}}, {what}", pos="right", gap=0, colour=colour)
        a, b = at(pts[-1][0] * (0.5, 0.67, 0.5, 0.74)[k], 0)
        words(c, a, b + (0.75, 0.32, 0.55, 0.3)[k], work)
