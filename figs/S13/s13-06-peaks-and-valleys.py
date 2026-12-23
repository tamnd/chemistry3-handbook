"""S13, Chapter 6, fig:tea-peaks-and-valleys. The same saw: each valley begins a new shell."""

from _s13 import page
from _s13_06 import FIRST, SYMBOL

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import physics as ph

TOPS, VALLEYS = (2, 10, 18, 36), (3, 11, 19)
assert [b - a for a, b in zip(TOPS, TOPS[1:], strict=False)] == [8, 8, 18]
assert all(FIRST[z] > max(FIRST[z - 1], FIRST[z + 1]) for z in TOPS) and all(FIRST[z] == min(FIRST[k] for k in range(1, z + 1)) for z in (11, 19))


@figure("s13-06-peaks-and-valleys", size=(FULL, 3.1), kind="graph",
        alt="The saw of the first prices with its tops and valleys marked. The tops are helium, neon, argon and krypton, with the "
            "proton numbers 2, 10, 18 and 36. The valleys right after them are lithium, sodium and potassium. From top to top it is 8, "
            "8 and 18 steps. Bands of two shades show where each new shell begins.")
def tops(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 37), (0, 29), box=(1.1, 1.3, 12.9, 7.0))
    for k, (a, b) in enumerate(((0, 2.5), (2.5, 10.5), (10.5, 18.5), (18.5, 37))):
        c.path([f(a, 0), f(b, 0), f(b, 29), f(a, 29)], closed=True, color=None, fill=tint("accent", 0.96 if k % 2 else 0.86), layer=FILL)
    f.axes("", r"\text{Price of the first electron}", "", "eV", xticks=(2, 10, 18, 36), yticks=range(0, 26, 5), grid=False)
    zs = range(1, 37)
    f.curve((list(zs), [FIRST[z] for z in zs]), width=0.9, color="muted")
    for z in TOPS:
        c.point(f(z, FIRST[z]), r=3.4, color="ink")
        c.label(f(z, FIRST[z]), rf"\mathrm{{{SYMBOL[z]}}}", pos="right" if z != 36 else "above", gap=5)
    for z in VALLEYS:
        c.point(f(z, FIRST[z]), r=3.4, color="ink", hollow=True)
        c.label(f(z, FIRST[z]), rf"\mathrm{{{SYMBOL[z]}}}", pos="below", gap=5)
    for a, b in zip(TOPS, TOPS[1:], strict=False):
        c.path([f(a + 0.3, 26.3), f(b - 0.3, 26.3)], color="ink", width=0.8, arrow="<->")
        c.text(f((a + b) / 2, 26.3), f"{b - a} steps", pos="above", gap=2)
    c.text((7.0, 0.35), "Proton number")
