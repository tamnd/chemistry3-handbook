"""B2, Chapter 7, fig:cit-electrons. One acetyl group, its four full trays, and the four books of one turn."""

from _b2_07 import FULL, LABEL, books, carbon, figure, page, say, tray

H = 2.35


@figure("b2-07-eight-electrons", size=(FULL, H), kind="graph",
        alt="Left, an acetyl group and four full trays, three round ones NADH and one square one FADH2, with two dots each: eight electrons. Right, the table of the four books: carbon 2 in the acetyl group and 2 in carbon dioxide, electrons 8 and 8 on four trays, phosphate 1 in water and 1 on GTP, Gibbs energy: the fall goes into the trays and GTP.")
def draw(c):
    page(c, FULL, H)
    for k in (0, 1):
        carbon(c, 0.7 + 0.5 * k, 3.0, True)
    c.segment((0.9, 3.0), (1.0, 3.0), width=1.2)
    say(c, 0.95, 2.35, "acetyl")
    c.arrow((1.7, 3.0), (2.5, 3.0), color=LABEL, width=1.4)
    for k, y in enumerate((5.1, 3.75, 2.4, 1.05)):
        tray(c, 3.35, y, True, k == 3, 0.36, "")
        say(c, 3.95, y, r"$\mathrm{FADH_2}$" if k == 3 else "NADH", "right")
    books(c, 6.0, 4.9, 7.3, {"carbon": ("2 in acetyl", r"2 $\mathrm{CO_2}$"), "electrons": ("8", "8 on 4 trays"), "protons": (r"2 $\mathrm{H_2O}$ bring H", r"2 $\mathrm{H^+}$"),
                              "phosphate": (r"$\mathrm{P_i}$", "1 on GTP"), "Gibbs energy": ("thioester", "trays, GTP")}, first=2.35, line=0.62)
