"""F4, Chapter 3, fig:sal-two-charges. A piece of the periodic table with the common oxidation numbers of some metals."""

from _f4_tags import MARK, page, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib.ptable import cell

NUMBERS = {"Ti": "III, IV", "V": "IV, V", "Cr": "III, VI", "Mn": "II, IV, VII", "Fe": "II, III", "Co": "II, III",
           "Cu": "I, II", "Sn": "II, IV", "Pt": "II, IV", "Au": "I, III", "Hg": "I, II", "Pb": "II, IV"}
W, H = 1.2, 1.14


@figure("f4-03-one-metal-two-charges", size=(FULL, 1.55), aspect="auto", kind="periodic-table",
        alt="The groups 4 to 14 of the periodic table, periods 4 to 6. Twelve metals are marked with their common "
            "oxidation numbers: titanium 3 and 4, vanadium 4 and 5, chromium 3 and 6, manganese 2, 4 and 7, iron 2 "
            "and 3, cobalt 2 and 3, copper 1 and 2, tin 2 and 4, platinum 2 and 4, gold 1 and 3, mercury 1 and 2, "
            "lead 2 and 4. All other fields are pale.")
def one_metal_two_charges(c):
    page(c, FULL, 1.55)
    n = 0
    for s in el.SYMBOLS:
        g, p = cell(s)
        if not (4 <= g <= 14 and -6 <= p <= -4 and p == int(p) and g == int(g)):
            continue
        x, y = 0.12 + W * (g - 4), 0.1 + H * (p + 6)
        words = NUMBERS.get(s, "")
        n += bool(words)
        c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="muted", width=0.6,
                  fill=tint(MARK, 0.86) if words else "white")
        c.label((x + W / 2, y + (0.73 if words else H / 2)), rf"\mathrm{{\smash[b]{{{s}}}}}", pos="center",
                color="ink" if words else "muted")
        if words:
            c.text((x + W / 2, y + 0.28), words, size="footnotesize", tick=True)
        if p == -4:
            c.text((x + W / 2, y + H + 0.2), str(int(g)), color="muted", size="footnotesize", tick=True)
    assert n == len(NUMBERS)
