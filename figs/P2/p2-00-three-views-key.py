"""P2, How to use this book, fig:p2-three-views-key. How to read the three views: one event, salt that dissolves."""

from _p2_02 import CLEAR, anion, cation, ch, glass

from chb.figlib import FULL, figure

LEFT = [("Na+", 2.2, 5.0), ("Cl-", 3.6, 6.6), ("Na+", 5.4, 4.6), ("Cl-", 6.9, 6.2), ("Na+", 8.0, 4.4), ("Cl-", 4.3, 3.4)]
BLOCK = [("Na+" if (i + j) % 2 else "Cl-", 3.1 + 0.95 * i, 1.0 + 0.95 * j) for i in range(5) for j in range(2)]
COUNT = {name: sum(1 for n, *_ in LEFT + BLOCK if n == name) for name in ("Na+", "Cl-")}
assert COUNT["Na+"] == COUNT["Cl-"] == 8


@figure("p2-00-three-views-key", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Salt dissolves, in three views. What you see: a glass of water with a small heap of salt. What the particles do: a "
            "block of sodium and chloride ions in rows, and six ions that have left it. What the symbols say: NaCl solid gives "
            "Na plus and Cl minus in water, and the concentration is the amount divided by the volume.")
def key(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    glass(see, 2.6, 2.4, 4.8, 5.4, 0.8, fill=CLEAR)
    see.polygon([(3.6, 2.45), (6.4, 2.45), (5.5, 3.1), (4.9, 3.25), (4.3, 3.0)], fill="#FFFFFF", width=0.6)
    see.text((5, 1.1), "a camera can show it", size="small", color="muted")
    for name, x, y in LEFT:
        (cation if name == "Na+" else anion)(do, (x, y + 0.9))
    for name, x, y in BLOCK:
        (cation if name == "Na+" else anion)(do, (x, y + 0.9))
    do.text((5, 0.7), "drawn, far too large", size="small", color="muted")
    symbols.label((5, 6.6), r"\mathrm{NaCl(s)}", pos="center")
    symbols.arrow((5, 5.9), (5, 4.9), width=0.8)
    symbols.label((5, 4.2), r"\mathrm{Na^+(aq)} + \mathrm{Cl^-(aq)}", pos="center")
    symbols.label((5, 2.5), "c = n/V", pos="center")
    symbols.text((5, 0.7), "you can calculate with it", size="small", color="muted")
