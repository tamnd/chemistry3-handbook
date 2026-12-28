"""B3, Chapter 14, fig:cpr-two-cuts. Water breaks one bond of a strand: attack in one line with the bond that breaks."""

from _b3 import page, tint
from _b3_01 import words
from _b3_04 import HOLD, OXYGEN, atom, bent, bond, ion, pair, ring5
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-14-one-cut-in-each-strand", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="In one line stand the oxygen of a water molecule, a phosphorus atom and the oxygen of carbon 3 prime of a sugar. A curved arrow goes from a free pair of the water to phosphorus, another one from the bond between phosphorus and the second oxygen to this oxygen. A base below takes a hydrogen ion from the water. A magnesium ion stands above, near the phosphate. The other bond of phosphorus goes down to the sugar of the next letter.")
def one_cut(c):
    page(c, FULL, 2.7)
    x, y = 3.0, 3.6
    o, p, lo = (x, y), (x + 2.7, y), (x + 4.1, y)
    bond(c, p, lo)
    s = ring5(c, lo[0] + 1.75, y + 0.2, 0.55, 90)
    bond(c, lo, s[3])
    c.segment(s[4], (s[4][0] + 0.1, y + 1.4), color="#374151", width=1.2)
    words(c, s[4][0] - 0.1, y + 1.65, "strand goes on", "right")
    bond(c, s[1], (s[1][0] + 0.55, s[1][1] + 0.3))
    words(c, s[1][0] + 0.65, s[1][1] + 0.4, "its base", "right")
    end(c, s[3][0] + 0.02, s[3][1] - 0.28, "3", "right")
    up, side = (p[0], y + 1.1), (p[0] - 0.85, y - 0.85)
    bond(c, p, up)
    bond(c, p, side, 2)
    o5 = (p[0] + 0.6, y - 1.0)
    bond(c, p, o5)
    t = ring5(c, p[0] + 1.75, y - 2.45, 0.55, 18)
    ch = (p[0] + 0.75, y - 1.85)
    bond(c, o5, ch)
    bond(c, ch, t[3])
    words(c, ch[0] - 0.15, ch[1] - 0.1, r"$5^\prime$", "left")
    words(c, p[0] + 2.5, y - 2.45, "the next letter keeps the phosphate", "right", "mutedtext")
    a = (p[0] + 1.0, y + 2.15)
    for q in (up, lo):
        bond(c, a, q, dash="dashed", width=0.9, colour="#4D7C0F")
    ion(c, *a, 0.46)
    h, h2, b = (x - 0.4, y - 1.0), (x - 0.75, y + 0.45), (x - 0.4, y - 2.45)
    bond(c, o, h)
    bond(c, o, h2)
    atom(c, *h, "H")
    atom(c, *h2, "H")
    atom(c, *up, r"$\mathrm{O}^-$", OXYGEN, 0.24)
    for q in (o, lo, o5, side):
        atom(c, *q, "O", OXYGEN)
    atom(c, *p, "P", "#C2410C")
    pair(c, x + 0.3, y, 0)
    bent(c, (x + 0.42, y + 0.03), (p[0] - 0.24, y + 0.06), 0.3)
    bent(c, ((p[0] + lo[0]) / 2, y - 0.06), (lo[0] + 0.02, y - 0.24), -0.26)
    c.rounded_rect(b[0] - 0.85, b[1] - 0.3, b[0] + 0.85, b[1] + 0.3, 0.14, fill=tint(HOLD, 0.8), color=HOLD, width=1.0)
    words(c, *b, "a base")
    pair(c, b[0], b[1] + 0.42, 90)
    bent(c, (b[0] - 0.12, b[1] + 0.52), (h[0] - 0.2, h[1] - 0.15), 0.18)
    bent(c, (x - 0.12, y - 0.55), (x - 0.02, y - 0.24), -0.16)
    words(c, x - 0.1, y + 1.2, "water", colour=OXYGEN)
    words(c, lo[0] + 0.55, y - 0.85, "this bond breaks", "right", "#BE123C")
    c.segment((lo[0] + 0.5, y - 0.8), ((p[0] + lo[0]) / 2 + 0.1, y - 0.12), color="#BE123C", width=0.7)
