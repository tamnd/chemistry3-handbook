"""E4, Chapter 9, the figures of the lab pages: three cups on a tray, the scale for letters, and the fourteen meteorite samples of the milestone."""

import math

# names
from _e4_wea import AIR, FULL, GREY, LINE, METAL, W, BACK, FILL, MAIN, dot, figure, page, plot, rect, ring, says, table, tint, words
# end


def oval(x, y, a, b):
    return [(x + a * math.cos(math.pi * k / 30), y + b * math.sin(math.pi * k / 30)) for k in range(60)]


@figure("e4-09-lab-three-cups", size=(FULL, 2.4), aspect="auto", kind="apparatus",
        alt="Three open plastic cups on a tray. The first holds wet sand, the second pieces of eggshell, the third a little salt. Each cup has a label with its name and the words lab, not for eating, not for drinking. A bottle of vinegar stands apart.")
def cups(c):
    page(c, FULL, 2.4)
    rect(c, 0.3, 0.55, 10.3, 0.8, colour=METAL, width=1.0, fill=tint(METAL, 0.6), layer=FILL)
    for k, name in enumerate(("sand", "shell", "salt")):
        x = 1.95 + 3.35 * k
        wide, low = 1.25, 0.95
        y0, y1 = 0.85, 4.3

        def side(y, s, a=x):
            return a + s * (low + (wide - low) * (y - y0) / (y1 - y0))

        c.path([(side(y1, -1), y1), (side(y0, -1), y0), (side(y0, 1), y0), (side(y1, 1), y1)], color=LINE, width=1.4)
        c.path(oval(x, y1, wide, 0.16), closed=True, color=LINE, width=1.2)
        if name == "sand":
            t = 1.45
            c.path([(side(y0, -1) + 0.03, y0 + 0.03), (side(y0, 1) - 0.03, y0 + 0.03), (side(t, 1) - 0.03, t), (side(t, -1) + 0.03, t)], closed=True, color=None, width=0, fill="#C8AD7F", layer=BACK)
        elif name == "shell":
            for i, (u, v, a) in enumerate(((-0.5, 1.0, 0.1), (0.05, 0.98, -0.1), (0.52, 1.02, 0.1), (-0.28, 1.22, -0.1), (0.3, 1.24, 0.12))):
                c.path([(x + u - 0.27, v - 0.06 + a), (x + u - 0.1, v + 0.1), (x + u + 0.15, v + 0.09), (x + u + 0.28, v - 0.05 - a), (x + u + 0.05, v - 0.08)], closed=True, color="#8A6D55", width=0.8, fill="#EBD5BF", layer=FILL)
        else:
            c.path([(x - 0.6, y0 + 0.03), (x - 0.25, 1.1), (x + 0.1, 1.17), (x + 0.6, y0 + 0.03)], closed=True, color=GREY, width=0.8, fill="#FFFFFF", layer=FILL)
        rect(c, x - 0.92, 1.95, x + 0.92, 3.75, colour=METAL, width=0.9, fill="#FFFFFF", layer=MAIN)
        words(c, x, 3.45, r"\textbf{" + name + "}", gap=0)
        words(c, x, 2.65, ["lab, not for", "eating, not", "for drinking"], gap=0, line=0.4)
    words(c, 5.3, 5.4, "open cups, no lid")
    x = 12.0
    c.path([(x - 0.7, 0.55), (x + 0.7, 0.55), (x + 0.7, 3.2), (x + 0.28, 3.9), (x + 0.28, 4.5), (x - 0.28, 4.5), (x - 0.28, 3.9), (x - 0.7, 3.2)], closed=True, color=LINE, width=1.4, fill=tint(AIR, 0.8), layer=FILL)
    rect(c, x - 0.35, 4.5, x + 0.35, 4.85, colour=LINE, width=1.0, fill=METAL, layer=FILL)
    words(c, x, 2.2, ["vinegar", r"5\%"], gap=0)
    words(c, x, 5.4, "with the adult")


def letter(c, x, y, r, depth, blur):
    """A letter E cut into a stone plate. r is how round its corners are (0 sharp), depth the darkness of the cut, blur how far its outline has grown."""
    w, h, t = 1.0, 1.6, 0.34
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, -h / 2 + t), (-w / 2 + t, -h / 2 + t), (-w / 2 + t, -t / 2), (w / 2 - 0.15, -t / 2), (w / 2 - 0.15, t / 2), (-w / 2 + t, t / 2), (-w / 2 + t, h / 2 - t), (w / 2, h / 2 - t), (w / 2, h / 2), (-w / 2, h / 2)]
    out = []
    n = len(pts)
    for i in range(n):
        (a, b), (p, q), (u, v) = pts[i - 1], pts[i], pts[(i + 1) % n]
        if r == 0:
            out.append((x + p, y + q))
            continue
        la, lb = ((a - p) ** 2 + (b - q) ** 2) ** 0.5, ((u - p) ** 2 + (v - q) ** 2) ** 0.5
        sa, sb = min(r, 0.5 * la), min(r, 0.5 * lb)
        s0, s1 = (p + (a - p) * sa / la, q + (b - q) * sa / la), (p + (u - p) * sb / lb, q + (v - q) * sb / lb)
        for j in range(7):
            m = j / 6
            out.append((x + (1 - m) ** 2 * s0[0] + 2 * m * (1 - m) * p + m * m * s1[0], y + (1 - m) ** 2 * s0[1] + 2 * m * (1 - m) * q + m * m * s1[1]))
    c.path(out, closed=True, color=tint(METAL, depth) if blur else METAL, width=0.8 + blur, fill=tint(METAL, depth), layer=MAIN)


@figure("e4-09-lab-letters-one-to-five", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="The letter E on five plates. At 5 all its edges are sharp. At 4 the corners are a little round, at 3 all edges are round, at 2 the letter is pale and swollen, and at 1 only a flat hollow is left.")
def scale(c):
    page(c, FULL, 1.75)
    for k, (n, r, depth, blur, name) in enumerate((("5", 0, 0.1, 0, "sharp"), ("4", 0.09, 0.2, 0.3, "a little round"), ("3", 0.24, 0.4, 2.0, "round"), ("2", 0.5, 0.62, 6.0, "just readable"), ("1", None, 0.78, 0, "a hollow"))):
        x = 1.55 + 2.6 * k
        rect(c, x - 1.05, 1.45, x + 1.05, 4.2, colour=GREY, width=1.0, fill=tint(GREY, 0.85), layer=BACK)
        if r is None:
            c.path(oval(x, 2.85, 0.6, 0.85), closed=True, color=None, width=0, fill=tint(METAL, 0.72), layer=MAIN)
        else:
            letter(c, x, 2.85, r, depth, blur)
        words(c, x, 1.05, r"\textbf{" + n + "}")
        words(c, x, 0.6, name)


@figure("e4-09-milestone-fourteen-points", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Fourteen points of strontium-87 over strontium-86 against rubidium-87 over strontium-86. They rise from 0.713 at 0.21 to about 0.749 at 0.72, and lie about a straight line, with a scatter. No line is drawn.")
def points(c):
    page(c, FULL, 3.4)
    f = lambda v: f"{v:.2f}"  # noqa: E731
    at = plot(c, (1.6, 1.35, W - 0.7, 7.4), (0, 0.8), (0.69, 0.75), [round(0.1 * k, 1) for k in range(9)], [0.69, 0.70, 0.71, 0.72, 0.73, 0.74, 0.75],
              r"$x = {}^{87}\mathrm{Rb}/{}^{86}\mathrm{Sr}$", r"$y = {}^{87}\mathrm{Sr}/{}^{86}\mathrm{Sr}$", grid=True, ytick=f)
    rows = table("samples.csv", "meteorites-rb-sr")
    assert len(rows) == 14
    colours = {"Peace": "#1D4ED8", "Orgueil": "#B45309", "Murray": "#0F766E", "Mokoia": "#BE123C", "Lance": "#6D28D9"}
    for r in rows:
        x, y = at(float(r["rb87_sr86"]), float(r["sr87_sr86"]))
        colour = colours[r["sample"].split("-")[0]]
        (ring if "yes" in (r["rb_brackets"], r["sr_brackets"]) else dot)(c, x, y, colour)
    for name, x, y, key in (("Mokoia", 0.24, 0.7112, "Mokoia"), ("Lancé", 0.29, 0.7178, "Lance"), ("Murray", 0.49, 0.7293, "Murray"), ("Peace River", 0.53, 0.7475, "Peace"), ("Peace River", 0.49, 0.7257, "Peace"), ("Peace River", 0.697, 0.7393, "Peace"), ("Orgueil", 0.54, 0.7415, "Orgueil")):
        words(c, *at(x, y), name, pos="center" if (name, x) in (("Peace River", 0.53), ("Orgueil", 0.54)) else "right", colour=colours[key])
    says(c, W - 0.2, 0.4, "measured")
