"""O2, Chapter 2, fig:add-opening. A fish in a jar of a museum, and the danger signs that its liquid has today. Jar and label are invented."""

from _o2_02 import FULL, STRUT, figure, math, np, page, say
from _o2_ghs import pictogram

COLOURS = "real"
H = 2.75


@figure("o2-02-opening-jar", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A glass jar with a lid. In a pale yellow liquid hangs a fish with scales and an open eye. The paper label says Formalin, 1910. To the "
            "right are three danger signs of today with their words: a skull for poisonous, two tubes over a hand for burns the skin and the eyes, "
            "and a person with a star on the chest for can cause cancer.")
def opening(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 0.9, 7.3, 0.35, 5.7
    c.rounded_rect(x0, y0, x1, y1, 0.45, color="ink", width=1.4, fill="white")
    c.rounded_rect(x0 + 0.13, y0 + 0.13, x1 - 0.13, y1 - 0.55, 0.36, color=None, width=0, fill="#F6EDC4")
    c.segment((x0 + 0.13, y1 - 0.55), (x1 - 0.13, y1 - 0.55), color="muted", width=0.8)
    c.rounded_rect(x0 + 0.35, y1, x1 - 0.35, y1 + 0.75, 0.12, color="ink", width=1.4, fill="#D9DCE1")
    t = np.linspace(0, 1, 60)
    half = 0.98 * np.sin(math.pi * t ** 0.8) ** 0.85
    x, y = 1.75 + 3.75 * t, 3.75
    body = [*zip(x, y + half), *zip(x[::-1], (y - 0.95 * half)[::-1])]
    c.polygon([(5.2, y + 0.18), (6.65, y + 0.95), (6.3, y), (6.65, y - 0.95), (5.2, y - 0.18)], fill="#9FB3BC", color="ink", width=1.0)
    c.polygon([(3.1, y + 0.9), (3.5, y + 1.32), (4.7, y + 0.95), (4.75, y + 0.45)], fill="#9FB3BC", color="ink", width=1.0)
    c.polygon(body, fill="#C6D3D8", color="ink", width=1.2)
    for i in range(8):
        for j in range(-3, 4):
            p, q = 3.15 + 0.3 * i + (0.15 if j % 2 else 0), y + 0.24 * j
            u = (p + 0.15 - 1.75) / 3.75
            if u < 0.97 and abs(q - y) + 0.13 < 0.93 * 0.98 * math.sin(math.pi * u ** 0.8) ** 0.85:
                c.arc((p, q), 0.14, -80, 80, color="#5B7480", width=0.6)
    c.arc((2.0, y), 0.98, -48, 48, color="ink", width=0.9)
    c.circle((2.33, y + 0.22), 0.17, color="ink", width=0.8, fill="white")
    c.circle((2.33, y + 0.22), 0.08, color="ink", width=0.4, fill="ink")
    c.path([(1.77, y - 0.12), (2.05, y - 0.2)], color="ink", width=0.9)
    c.rounded_rect(2.35, 0.75, 5.85, 2.25, 0.05, color="#8A7A4A", width=0.9, fill="#FBF7E6")
    c.text((4.1, 1.78), STRUT + "Formalin", size="large")
    c.text((4.1, 1.15), STRUT + "1910")
    for k, (code, a, b) in enumerate((("GHS06", "poisonous when it is swallowed,", "breathed in or on the skin"),
                                      ("GHS05", "burns the skin and the eyes", ""), ("GHS08", "can cause cancer", ""))):
        v = 5.75 - 2.15 * k
        pictogram(c, 8.65, v, 0.92, code)
        say(c, 9.8, v + (0.2 if b else 0), *([a, b] if b else [a]), pos="right")
