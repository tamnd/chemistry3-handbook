"""O3, Chapter 6: sort the ten."""

from _o3_06 import CENTRE, GREY, IN, MARK, OUT, PASS, RULED_OUT, Canvas, ball, dots, frame, general, lines, math, page, words

from chb.figlib import FULL, figure


@figure("o3-06-sort-the-ten", size=(FULL, 3.3), aspect="auto", kind="particles",
        alt="Ten small drawings in two groups. Six valleys: ethanol, the tert-butyl cation, an enolate, staggered ethane, the tetrahedral middle of an ester reaction, and the methyl radical. Four passes: a carbon "
            "atom with two half bonds, three hydrogen atoms in a row, ethane with its hydrogen atoms one behind the other, and flat ammonia.")
def sort_the_ten(c):
    page(c, FULL, 3.3)
    frame(c, 0.15, 0.2, 7.95, 7.6, CENTRE, 0.95)
    frame(c, 8.2, 0.2, 13.45, 7.6, PASS, 0.95)
    words(c, 4.05, 7.2, "six valleys: one can keep it", CENTRE)
    words(c, 10.82, 7.2, "four passes: one cannot", PASS)
    x, y = [1.5, 4.05, 6.6], [5.35, 2.05]

    def smiles(text, xy, u, v, colours=None):
        cc = Canvas()
        b = general(cc, text, xy, 0, 0)[0].box
        general(c, text, xy, u - (b[2] - b[0]) / 2, v, colours)

    def newman(u, v, back):
        for k in range(3):
            t = math.radians(90 + 120 * k + back)
            c.segment((u + 0.42 * math.cos(t), v + 0.42 * math.sin(t)), (u + 0.72 * math.cos(t), v + 0.72 * math.sin(t)), color="ink", width=1.1)
            c.text((u + 0.96 * math.cos(t), v + 0.96 * math.sin(t)), "H", gap=0, color="mutedtext")
        c.circle((u, v), 0.42, fill="white", color="ink", width=1.1, layer=MARK)
        for k in range(3):
            t = math.radians(90 + 120 * k)
            c.segment((u, v), (u + 0.66 * math.cos(t), v + 0.66 * math.sin(t)), color="ink", width=1.4, layer=MARK)
            c.text((u + 0.88 * math.cos(t), v + 0.88 * math.sin(t)), "H", gap=0)

    smiles("[CH3:1][CH2:2][OH:3]", {1: (0, 0), 2: (0.87, 0.5), 3: (1.74, 0)}, x[0], y[0])
    smiles("[CH3:1][C+:2]([CH3:3])[CH3:4]", {1: (-0.87, -0.5), 2: (0, 0), 3: (0.87, -0.5), 4: (0, 1)}, x[1], y[0])
    smiles("[CH2:1]=[C:2]([O-:3])[CH3:4]", {1: (-0.87, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.87, -0.5)}, x[2], y[0])
    newman(x[0], y[1], 60)
    smiles("[CH3:1][C:2]([O-:3])([OH:4])[O:5][CH3:6]", {1: (-1, 0), 2: (0, 0), 3: (0, 1), 4: (0, -1), 5: (1, 0), 6: (1.6, -0.8)}, x[1], y[1])
    c.text((x[2], y[1]), "C", gap=0)
    for t in (90, 210, 330):
        a = math.radians(t)
        c.segment((x[2] + 0.2 * math.cos(a), y[1] + 0.2 * math.sin(a)), (x[2] + 0.6 * math.cos(a), y[1] + 0.6 * math.sin(a)), color="ink", width=1.1)
        c.text((x[2] + 0.8 * math.cos(a), y[1] + 0.8 * math.sin(a)), "H", gap=0)
    c.circle((x[2] + 0.24, y[1] + 0.17), 0.045, fill=RULED_OUT, color=RULED_OUT)
    u = [9.5, 12.15]
    for d, name, colour in ((-0.85, "HO", IN), (0.85, "Br", OUT)):
        c.text((u[0] + d * 1.12, y[0]), name, gap=0, color=colour)
        dots(c, (u[0] + d * 0.15, y[0]), (u[0] + d * 0.9, y[0]), "ink", 4)
    c.text((u[0], y[0]), "C", gap=0)
    for dx, dy in ((0, 0.75), (-0.25, -0.72), (0.3, -0.66)):
        c.segment((u[0] + 0.25 * dx, y[0] + 0.25 * dy), (u[0] + 0.72 * dx, y[0] + 0.72 * dy), color="ink", width=1.1)
        c.text((u[0] + dx, y[0] + dy), "H", gap=0)
    for d in (-0.85, 0, 0.85):
        ball(c, u[1] + d, y[0], GREY, "H", 0.25, 0.75)
    for d in (-0.425, 0.425):
        dots(c, (u[1] + d - 0.2, y[0]), (u[1] + d + 0.2, y[0]), "ink", 3)
    newman(u[0], y[1], 20)
    c.text((u[1], y[1]), "N", gap=0)
    for t in (90, 210, 330):
        a = math.radians(t)
        c.segment((u[1] + 0.2 * math.cos(a), y[1] + 0.2 * math.sin(a)), (u[1] + 0.6 * math.cos(a), y[1] + 0.6 * math.sin(a)), color="ink", width=1.1)
        c.text((u[1] + 0.8 * math.cos(a), y[1] + 0.8 * math.sin(a)), "H", gap=0)
    for p, rows in (((x[0], y[0]), ["ethanol"]), ((x[1], y[0]), ["\\textit{tert}-butyl", "cation"]), ((x[2], y[0]), ["an enolate"]), ((x[0], y[1]), ["ethane,", "staggered"]),
                    ((x[1], y[1]), ["tetrahedral middle", "of an ester"]), ((x[2], y[1]), ["methyl", "radical"]), ((u[0], y[0]), ["S$_{\\mathrm{N}}$2, two", "half bonds"]),
                    ((u[1], y[0]), ["H moves from", "H to H"]), ((u[0], y[1]), ["ethane, one H", "behind the other"]), ((u[1], y[1]), ["ammonia,", "all in a plane"])):
        lines(c, p[0], p[1] - 1.45, rows, "mutedtext", leading=0.38)
