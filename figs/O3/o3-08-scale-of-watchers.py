"""O3, Chapter 8, fig:kie-scale. The six places of glucose on a line of factors, with the usual ranges and the two ends of the model."""

from _o3_08 import FILL, FULL, HEAVY, IN, OUT, POINT, SUGAR, factor_line, figure, page, say, tint
@figure("o3-08-scale-of-watchers", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="A line of factors from 0.7 to 1.4. Usual range for a carbon atom that closes: 0.8 to 0.9. For one that opens: 1.1 to 1.2. C1 of glucose "
            "stands at 1.119, in the second range. C2, C3, C4, C5 and C6 crowd near 1. Open points at 0.70 and 1.42 are the ends of the model.")
def scale(c):
    page(c, FULL, 2.0)
    y = 1.5
    at = factor_line(c, 0.6, 12.8, y, 0.68, 1.45, [0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4])
    for a, b, t in ((0.8, 0.9, "closes"), (1.1, 1.2, "opens")):
        c.polygon([(at(a), y), (at(b), y), (at(b), y + 0.55), (at(a), y + 0.55)], fill=tint(IN if a < 1 else OUT, 0.75), color=None, layer=FILL)
        say(c, (at(a) + at(b)) / 2, 0.35, t, IN if a < 1 else OUT)
    for v in (1 / 1.42, 1.42):
        c.circle((at(v), y + 0.28), 0.09, fill="white", color=POINT, width=1.0)
        c.text((at(v), y + 0.28), f"${v:.2f}$", pos="above", gap=5)
    say(c, at(1 / 1.42) - 0.3, 3.0, "end of the model", "mutedtext", "right")
    say(c, at(1.42) + 0.3, 3.0, "end of the model", "mutedtext", "left")
    where = {"C4": (-1.15, 3.35), "C5": (-0.55, 4.05), "C6": (0.1, 4.6), "C3": (0.75, 4.05), "C2": (1.35, 3.35), "C1": (0, 4.05)}
    for n, v in SUGAR:
        dx, h = where[n]
        x = at(v)
        if n == "C6":
            c.segment((x, y + 0.28), (x + 0.02, h - 0.2), color="muted", width=0.6)
        else:
            c.segment((x, y + 0.28), (x + dx, h - 0.2), color="muted", width=0.6)
        c.circle((x, y + 0.28), 0.09, fill=HEAVY, color=HEAVY, width=0.8)
        say(c, x + dx, h, r"\textbf{C1} 1.119" if n == "C1" else n)
