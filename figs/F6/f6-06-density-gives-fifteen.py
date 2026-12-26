"""F6, Chapter 6, fig:atw-fifteen. Three equal flasks with the densities that Avogadro used; divide by the first one."""

from _f6_06 import ATOM, FULL, GLASS, GREY, INK, SOURCE, WATER, figure, page, say, smooth, tint


DENSITY = (("hydrogen", 0.07321, "0.07321", ATOM["H"]), ("oxygen", 1.10359, "1.10359", ATOM["O"]), ("steam", 0.625, "0.625", WATER))
SPOTS = ((-0.62, 0.35), (0.05, 0.62), (0.62, 0.3), (-0.75, -0.3), (-0.12, -0.05), (0.7, -0.38), (-0.35, -0.72), (0.3, -0.65))
assert [round(d / 0.07321, 2) for _, d, _, _ in DENSITY] == [1.0, 15.07, 8.54]


@figure("f6-06-density-gives-fifteen", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three equal round flasks with eight dots in each. Under them the density with air as 1, and this number divided by "
            "that of hydrogen: hydrogen 0.07321, 1; oxygen 1.10359, 15.07; steam 0.625, 8.54.")
def density_gives_fifteen(c):
    page(c, FULL, 2.75)
    say(c, 0.1, 1.95, ["density,", "air = 1"], pos="right", color=GREY)
    say(c, 0.1, 0.75, ["divided by", "hydrogen"], pos="right", color=GREY)
    for k, (name, density, words, colour) in enumerate(DENSITY):
        x, y = 3.6 + 3.75 * k, 4.45
        c.polygon([(x - 0.3, 6.6), (x - 0.3, 5.3), (x + 0.3, 5.3), (x + 0.3, 6.6)], color=None, fill="#F4F9FC")
        c.circle((x, y), 1.2, n=60, color=GLASS, fill="#F4F9FC", width=1.4)
        c.polygon([(x - 0.27, 6.0), (x - 0.27, 5.45), (x + 0.27, 5.45), (x + 0.27, 6.0)], color=None, fill="#F4F9FC")
        for s in (-1, 1):
            c.path([(x + s * 0.3, 5.6), (x + s * 0.3, 6.55), (x + s * 0.4, 6.65)], color=GLASS, width=1.4)
        for u, v in SPOTS:
            c.circle((x + u, y + v), 0.13, n=24, color=colour, fill=tint(colour, 0.45), width=0.9)
        say(c, x, 2.75, rf"\textbf{{{name}}}", size="normalsize")
        say(c, x, 1.75, words, color=SOURCE, size="normalsize")
        say(c, x, 0.55, rf"\textbf{{{density / 0.07321:.2f}}}" if k else r"\textbf{1}", color=INK, size="large")
    c.segment((0.1, 1.15), (13.3, 1.15), color=GREY, width=0.6)
