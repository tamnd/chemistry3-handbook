"""S13, Chapter 7, fig:roo-summary-floor-flat-room. The words of the chapter from the shell down to the electron, for sulfur."""

from _s13 import page
from _s13_07 import SUB, room
from _s13_tags import INKS, box, link

from chb.figlib import FULL, boxes, figure

assert boxes.fill(4, 3) == ["ud", "u", "u"]


@figure("s13-07-summary-floor-flat-room", size=(FULL, 2.35), kind="map",
        alt="Four boxes in a row with arrows. A shell, the floor, for example shell 3, has subshells, the flats: 3s, 3p, 3d. A subshell has orbitals, the "
            "rooms: 1, 3 or 5. An orbital has room for two electrons, the guests, an arrow up and an arrow down. Below, the outer shell of sulfur as "
            "boxes: 3s has two arrows, 3p has four in three rooms, 3d is empty. It is written 3s2 3p4.")
def chain(c):
    page(c, FULL, 2.35)
    y = 4.6
    b = [box(c, x, y, 2.55, 1.35, words, colour=ink) for x, words, ink in (
        (1.4, [r"\textbf{shell}", "floor"], INKS[2]), (4.95, [r"\textbf{subshell}", "flat"], INKS[0]),
        (8.5, [r"\textbf{orbital}", "room"], INKS[1]), (12.05, [r"\textbf{electron}", "guest"], INKS[2]))]
    for p, q in zip(b, b[1:], strict=False):
        link(c, p, q)
    for x, words in ((3.17, "1, 2, 3, 4"), (6.72, "1, 3, 5"), (10.27, "2 at most")):
        c.text((x, y + 0.95), words, pos="center", color="mutedtext", size="footnotesize")
    c.segment((0.2, 3.35), (13.25, 3.35), color="muted", width=0.5, dash="dashed")
    side, x, y = 0.6, 2.9, 1.55
    c.text((0.2, y + side / 2), "shell 3 of sulfur", pos="right", gap=0)
    for kind, held in (("s", ("ud",)), ("p", ("ud", "u", "u")), ("d", ("",) * 5)):
        for i, arrows in enumerate(held):
            room(c, x + i * side, y, arrows, side, kind)
        n = sum(map(len, held))
        c.label((x + len(held) * side / 2, y + side), rf"3\mathrm{{{kind}}}", pos="above", gap=3, color=SUB[kind])
        c.label((x + len(held) * side / 2, 0.75), rf"3\mathrm{{{kind}}}^{{{n}}}" if n else r"\text{empty}", pos="center")
        x += len(held) * side + 0.55
    c.text((0.2, 0.75), "you write", pos="right", gap=0)
    c.text((x + 0.0, y + side / 2 + 0.24), "two unpaired", pos="right")
    c.text((x + 0.0, y + side / 2 - 0.24), "electrons", pos="right")
