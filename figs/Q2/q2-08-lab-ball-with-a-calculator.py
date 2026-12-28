"""Q2, Chapter 8, fig:sur-lab-sheet. Four new ions with their radii, and two empty columns."""
from _q2_08 import FULL, MINUS, PLUS, figure, lines, page, tint


@figure("q2-08-lab-ball-with-a-calculator", size=(FULL, 3.0), kind="drawing",
        alt="A sheet with four rows. Each row has a ball drawn to scale, the name of an ion and its radius: rubidium plus 152 pm, caesium plus 167 pm, bromide 196 pm, iodide 220 pm. Two empty columns are headed plain radius and with your rule.")
def chart(c):
    page(c, FULL, 3.0)
    lines(c, 4.55, 7.15, "radius, pm", color="muted")
    lines(c, 7.6, 7.35, "plain radius,", "kJ/mol", color="muted", step=0.4)
    lines(c, 11.2, 7.35, "with your rule,", "kJ/mol", color="muted", step=0.4)
    for i, (n, r, s) in enumerate((("Rb", 152, "+"), ("Cs", 167, "+"), ("Br", 196, "-"), ("I", 220, "-"))):
        y = 5.7 - 1.55 * i
        col = PLUS if s == "+" else MINUS
        c.circle((1.2, y), 0.72 * r / 220, color=col, fill=tint(col, 0.65), width=1.0)
        c.text((2.6, y), rf"$\mathrm{{{n}}}^{s}$", pos="center", gap=0)
        lines(c, 4.55, y, str(r))
        for x0, x1 in ((6.0, 9.2), (9.6, 12.8)):
            c.polygon([(x0, y - 0.55), (x1, y - 0.55), (x1, y + 0.55), (x0, y + 0.55)], color="muted", fill="white", width=0.8)
