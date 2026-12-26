"""O3, Chapter 6: sort the ten."""

from _o3_06 import GREY, IN, MARK, OUT, RULED_OUT, Canvas, ball, dots, general, lines, math, page, words

from chb.figlib import FULL, figure


@figure("o3-06-sort-the-ten", size=(FULL, 3.3), aspect="auto", kind="particles",
        alt="Ten small drawings with the numbers 1 to 10, not sorted. 1 ethanol. 2 a carbon atom with two half bonds. 3 the tert-butyl cation. 4 staggered ethane. "
            "5 three hydrogen atoms in a row. 6 an enolate. 7 ethane with its hydrogen atoms one behind the other. 8 the tetrahedral middle of an ester reaction. "
            "9 the methyl radical. 10 ammonia with its four atoms in one plane.")
def sort_the_ten(c):
    page(c, FULL, 3.3)
    x, y = [1.42 + 2.69 * k for k in range(5)], [6.25, 2.3]
    place = {n: (x[(n - 1) % 5], y[(n - 1) // 5]) for n in range(1, 11)}
    for n, (a, b) in place.items():
        words(c, a - 1.1, b + 1.35, f"\\textbf{{{n}}}")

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

    smiles("[CH3:1][CH2:2][OH:3]", {1: (0, 0), 2: (0.87, 0.5), 3: (1.74, 0)}, *place[1])
    smiles("[CH3:1][C+:2]([CH3:3])[CH3:4]", {1: (-0.87, -0.5), 2: (0, 0), 3: (0.87, -0.5), 4: (0, 1)}, *place[3])
    smiles("[CH2:1]=[C:2]([O-:3])[CH3:4]", {1: (-0.87, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.87, -0.5)}, *place[6])
    newman(*place[4], 60)
    smiles("[CH3:1][C:2]([O-:3])([OH:4])[O:5][CH3:6]", {1: (-1, 0), 2: (0, 0), 3: (0, 1), 4: (0, -1), 5: (1, 0), 6: (1.6, -0.8)}, *place[8])
    for n, atom in ((9, "C"), (10, "N")):
        a, b = place[n]
        c.text((a, b), atom, gap=0)
        for t in (90, 210, 330):
            u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
            c.segment((a + 0.2 * u, b + 0.2 * v), (a + 0.6 * u, b + 0.6 * v), color="ink", width=1.1)
            c.text((a + 0.8 * u, b + 0.8 * v), "H", gap=0)
    c.circle((place[9][0] + 0.24, place[9][1] + 0.17), 0.045, fill=RULED_OUT, color=RULED_OUT)
    a, b = place[2]
    for d, name, colour in ((-0.85, "HO", IN), (0.85, "Br", OUT)):
        c.text((a + d * 1.12, b), name, gap=0, color=colour)
        dots(c, (a + d * 0.15, b), (a + d * 0.9, b), "ink", 4)
    c.text((a, b), "C", gap=0)
    for dx, dy in ((0, 0.75), (-0.25, -0.72), (0.3, -0.66)):
        c.segment((a + 0.25 * dx, b + 0.25 * dy), (a + 0.72 * dx, b + 0.72 * dy), color="ink", width=1.1)
        c.text((a + dx, b + dy), "H", gap=0)
    a, b = place[5]
    for d in (-0.85, 0, 0.85):
        ball(c, a + d, b, GREY, "H", 0.25, 0.75)
    for d in (-0.425, 0.425):
        dots(c, (a + d - 0.2, b), (a + d + 0.2, b), "ink", 3)
    newman(*place[7], 20)
    names = {1: ["ethanol"], 2: ["S$_{\\mathrm{N}}$2, two", "half bonds"], 3: ["\\textit{tert}-butyl", "cation"], 4: ["ethane,", "staggered"], 5: ["H moves from", "H to H"],
             6: ["an enolate"], 7: ["ethane, one H", "behind the other"], 8: ["tetrahedral middle", "of an ester"], 9: ["methyl", "radical"], 10: ["ammonia,", "all in a plane"]}
    for n, rows in names.items():
        lines(c, place[n][0], place[n][1] - 1.62, rows, "mutedtext", leading=0.38)
