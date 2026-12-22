"""F2, Chapter 13, problem was-four-faults. A store with four faults."""

from _f2_13_store import ACID, GOOD, SOLID, SOLVENT, STEEL, bottle, pot, tint, tray, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-problem-store", size=(0.95 * FULL, 2.85), kind="drawing",
        alt="A cabinet and an ordinary fridge. On top of the cabinet, higher than a head, stands a large bottle of phosphoric acid. On the upper board stand two jars, sodium chloride and copper sulfate. On the lower board "
            "phosphoric acid and ammonia solution stand in one tray. Beside the cabinet a bottle of diethyl ether stands in a tray; its label has empty lines for received and opened. In the fridge stand a bottle of "
            "acetone and a sandwich.")
def store(c):
    c.view(0, 12.73, 0, 6.22)
    c.segment((0.2, 0.3), (12.5, 0.3), width=1.1)
    x0, x1 = 0.6, 5.2
    c.polygon([(x0, 0.3), (x1, 0.3), (x1, 4.2), (x0, 4.2)], fill=tint(STEEL, 0.92), color=STEEL, width=1.8)
    c.segment((x0, 2.4), (x1, 2.4), color=STEEL, width=1.6)
    bottle(c, 2.9, 4.24, ["phosphoric", "acid"], ACID, w=1.35, h=1.95)
    pot(c, 1.9, 2.43, ["sodium", "chloride"], SOLID)
    pot(c, 3.9, 2.43, ["copper", "sulfate"], SOLID)
    tray(c, 1.15, 4.65, 0.42)
    bottle(c, 1.95, 0.47, ["phosphoric", "acid"], ACID)
    bottle(c, 3.85, 0.47, ["ammonia", "solution"], GOOD)
    tray(c, 5.75, 8.0, 0.36)
    bottle(c, 6.88, 0.42, (), SOLVENT, w=1.75, h=2.9, level=0.5)
    c.rounded_rect(5.98, 0.72, 7.78, 2.2, 0.04, fill="white", color=SOLVENT, width=0.9)
    words(c, 6.88, 1.97, "diethyl ether")
    for y, name in ((1.5, "received"), (1.0, "opened")):
        words(c, 6.05, y, name, pos="right", size="scriptsize")
        c.segment((7.28, y - 0.12), (7.7, y - 0.12), color="muted", width=0.6)
    x = 8.7
    c.rounded_rect(x, 0.3, x + 2.7, 5.3, 0.12, fill=tint(STEEL, 0.75), color=STEEL, width=1.4)
    c.polygon([(x + 0.22, 0.55), (x + 2.48, 0.55), (x + 2.48, 5.05), (x + 0.22, 5.05)], fill="white", color=STEEL, width=0.8)
    c.polygon([(x + 2.75, 0.3), (x + 3.4, 0.05), (x + 3.4, 5.55), (x + 2.75, 5.3)], fill=tint(STEEL, 0.82), color=STEEL, width=1.4)
    for y in (2.0, 3.6):
        c.segment((x + 0.22, y), (x + 2.48, y), color=STEEL, width=1.3)
    c.circle((x + 1.35, 4.88), 0.14, fill="#F7D25C", color="#B3471B", width=0.9)
    c.polygon([(x + 0.7, 2.04), (x + 1.95, 2.04), (x + 1.9, 2.62)], fill="#E8CF9A", color="#A9772F", width=0.9)
    c.segment((x + 0.74, 2.1), (x + 1.92, 2.45), color="#5C8A3A", width=1.6)
    bottle(c, x + 1.35, 0.6, ["acetone"], SOLVENT, w=1.0, h=1.35)
