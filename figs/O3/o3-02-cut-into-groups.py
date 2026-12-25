"""O3, Chapter 2: cut into groups."""

from _o3_02_draw import FULL, page, LARGE_RING, np, SMALL_RING, tint, words, figure


INKS = {"CH_3": LARGE_RING, "CH_2": SMALL_RING, "CH": "#0F6868"}


def piece(c, x, y, name, w=0.95, h=0.7):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14, fill=tint(INKS[name], 0.85), color=INKS[name], width=1.0)
    words(c, x, y, "$\\mathrm{" + name + "}$")


@figure("o3-02-cut-into-groups", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="2-Methylbutane as five groups in boxes: three CH3, one CH2 and one CH, joined by four bonds. A dashed cut goes "
            "through the middle of each bond. On the right the same pieces in three piles with their neighbours: CH3 beside "
            "one carbon atom, CH2 between two, CH between three.")
def cut_into_groups(c):
    page(c, FULL, 2.5)
    y0, dx, dy = 2.1, 1.85, 1.75
    places = [(0.8, y0, "CH_3"), (0.8 + dx, y0, "CH"), (0.8 + 2 * dx, y0, "CH_2"), (0.8 + 3 * dx, y0, "CH_3"), (0.8 + dx, y0 + dy, "CH_3")]
    for a, b in ((0, 1), (1, 2), (2, 3), (1, 4)):
        p, q = np.array(places[a][:2]), np.array(places[b][:2])
        u = (q - p) / np.linalg.norm(q - p)
        r = 0.48 if u[0] else 0.35
        c.segment(p + r * u, q - r * u, color="ink", width=1.3)
        m, n = (p + q) / 2, np.array([-u[1], u[0]])
        c.segment(m - 0.62 * n, m + 0.62 * n, color="#BE123C", width=1.2, dash="dashed")
    for p in places:
        piece(c, *p)
    words(c, 3.6, 0.75, "four cuts, five groups", "mutedtext")
    for k, (name, n, t) in enumerate((("CH_3", 3, "one carbon neighbour"), ("CH_2", 1, "two"), ("CH", 1, "three"))):
        y = 4.7 - 1.35 * k
        words(c, 7.95, y, f"{n} ×", pos="right")
        piece(c, 9.25, y, name)
        words(c, 9.9, y, t, "mutedtext", pos="right")
