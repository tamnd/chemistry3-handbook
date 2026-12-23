"""F5, Chapter 1, the opening: a formula that comes through a slit, one character at a time."""

from _f5_01 import CHOSEN, FINE, RAW, STRUT, card, lines, page, plate, strip, tint, tt

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

LIME = "Ca(OH)2"


@figure("f5-01-opening-strip", size=(FULL, 2.0), kind="drawing",
        alt="A strip of paper with seven boxes for the formula Ca(OH)2 lies under a sheet. The sheet has one slit, and only the capital "
            "letter H can be seen in it. The other six boxes are hidden. A question under the slit asks how many H there are.")
def opening(c):
    page(c, FULL, 2.0)
    w, y = 1.15, 2.35
    x0 = 6.73 - 4.5 * w
    c.polygon([(0.3, y), (13.16, y), (13.16, y + 1.1), (0.3, y + 1.1)], fill="#FFFDF5", color="ink", width=0.9)
    card(c, 1.5, 1.5, 11.96, 4.3, color="muted", fill="#DDE3EA", width=1.0)
    for k in range(7):
        a = x0 + k * w
        if k == 4:
            continue
        c.path([(a, y), (a + w, y), (a + w, y + 1.1), (a, y + 1.1)], closed=True, color="muted", width=0.7, dash="dashed")
    a = x0 + 4 * w
    c.polygon([(a, y - 0.08), (a + w, y - 0.08), (a + w, y + 1.18), (a, y + 1.18)], fill="#FFFDF5", color=CHOSEN, width=2.0)
    c.text((a + w / 2, y + 0.55), tt("H"), size="Large")
    c.text((6.73, 4.68), STRUT + "the strip: seven characters in a row")
    c.arrow((12.3, y + 0.55), (12.95, y + 0.55), color="muted", width=1.4)
    c.text((a + w / 2, 0.95), STRUT + "An H. How many of them?", color=CHOSEN)
    c.text((a + w / 2, 0.4), STRUT + "The answer comes two characters later.", color=RAW)


@figure("f5-01-three-views-lime", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of calcium hydroxide. What you see: a closed jar with a white powder. What the particles do: three calcium ions with two "
            "positive charges stand among six hydroxide ions, two for each calcium. What the symbols say: the formula as a strip of seven "
            "characters, C, a, bracket, O, H, bracket, 2.")
def lime(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.rounded_rect(2.4, 1.6, 7.6, 7.0, 0.5, color="ink", width=1.1, fill="#F8FAFC")
    see.polygon([(2.5, 2.0), (2.9, 1.7), (7.1, 1.7), (7.5, 2.0), (7.5, 4.9), (6.2, 5.2), (4.8, 4.95), (3.4, 5.25), (2.5, 5.0)], fill="#E9ECEF",
                color="muted", width=0.7)
    see.rounded_rect(2.2, 7.0, 7.8, 7.9, 0.2, color="ink", width=1.0, fill="#94A3B8")
    see.rounded_rect(3.2, 2.6, 6.8, 4.2, 0.15, color="muted", width=0.7, fill="white")
    see.label((5, 3.4), r"\mathrm{Ca(OH)_2}", pos="center")
    see.text((5, 0.75), STRUT + "a white powder", size=FINE)
    for x, y in ((2.0, 2.7), (5.2, 4.8), (8.0, 6.9)):
        el.atom(do, (x, y), "Ca", r=0.95, charge=2, size=FINE)
    for x, y in ((4.3, 2.4), (2.0, 5.0), (7.6, 4.3), (2.9, 7.1), (5.5, 7.4), (7.2, 2.0)):
        el.atom(do, (x - 0.3, y), "O", r=0.62, show="none")
        el.atom(do, (x + 0.5, y + 0.2), "H", r=0.4, show="none")
        do.label((x - 0.3, y + 0.6), "-", pos="above", gap=0.5, size=FINE)
    do.text((5, 0.75), STRUT + "two hydroxides for one", size=FINE)
    strip(symbols, 0.6, 4.6, LIME, w=1.257, h=1.5)
    symbols.text((5, 3.3), STRUT + "seven characters,", size=FINE)
    symbols.text((5, 2.3), STRUT + "one after the other", size=FINE)


@figure("f5-01-what-you-see", size=(FULL, 2.35), kind="drawing",
        alt="Two looks at Ca(OH)2. Left, a person sees the whole formula, takes the bracket as one group and doubles it in the head. Right, a program "
            "has one character before it, the H at place five. What it knows is only what it wrote down: one list with calcium 1 and one list "
            "with oxygen 1.")
def two_looks(c):
    page(c, FULL, 2.35)
    card(c, 0.05, 0.1, 6.45, 5.9, fill="#FBFCFD")
    card(c, 6.95, 0.1, 13.4, 5.9, fill="#FBFCFD")
    c.text((3.25, 5.5), STRUT + "a person")
    c.text((10.17, 5.5), STRUT + "a program")
    c.rounded_rect(2.98, 3.35, 4.52, 4.4, 0.2, color=CHOSEN, width=1.5, fill=tint(CHOSEN, 0.85))
    c.label((2.9, 3.87), r"\mathrm{Ca}", pos="left", gap=0, size="Large")
    c.label((3.07, 3.85), r"\mathrm{(OH)_2}", pos="right", gap=0, size="Large")
    c.path([(4.3, 3.25), (4.2, 2.85), (3.75, 2.8), (3.6, 3.2)], color=CHOSEN, width=1.4, arrow="->", smooth=True)
    lines(c, 0.5, 2.1, ["The 2 belongs to the whole", "bracket. So there are two O", "and two H. Seen at once."])
    fills = {k: "#E5E7EB" for k in range(7)} | {4: tint(CHOSEN, 0.8)}
    mids = strip(c, 7.4, 3.5, LIME, w=0.8, h=0.85, fills=fills, inks={k: RAW for k in range(7)} | {4: "ink"}, places=True)
    c.arrow((mids[4][0], 4.95), (mids[4][0], 4.42), color=CHOSEN, width=1.6)
    plate(c, 8.65, 1.75, {"Ca": 1}, 2.3)
    plate(c, 11.7, 1.75, {"O": 1}, 2.3, color=CHOSEN)
    c.text((10.17, 1.15), STRUT + "Two lists are all it has.")
    c.text((10.17, 0.6), STRUT + "It has not met the 2 yet.")
