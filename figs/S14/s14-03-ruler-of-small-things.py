"""S14, Chapter 3, fig:brg-ruler-of-small-things. Things and waves on a ruler with steps of ten, from an atom to a grain."""

import math

from _s14_03 import MARK, MINUS, PLUS, RAY, STRUT, page, tint, wave

from chb.figlib import FULL, figure

X0, STEP = 1.2, 1.62                # the place of 0.1 nm, and the width of one step of ten


def at(nm):
    return X0 + STEP * (math.log10(nm) + 1)


@figure("s14-03-ruler-of-small-things", size=(FULL, 2.35), kind="graph",
        alt="A ruler from 0.1 nanometres to 1 millimetre in seven steps of ten. Things over it: an atom at 0.25 nanometres, a bacterium at 1000, a red blood cell at 7000, a hair at 0.1 millimetres, a grain of salt at 0.5 millimetres. Waves under it: X-rays at 0.1 nanometres and green light at 500 nanometres.")
def ruler(c):
    page(c, FULL, 2.35)
    y = 2.75
    c.rounded_rect(X0 - 0.6, y - 0.32, at(1e6) + 0.55, y + 0.32, 0.06, color=MARK, width=0.9, fill=tint(MARK, 0.9))
    for k, words in enumerate((r"0.1\,\mathrm{nm}", r"1\,\mathrm{nm}", r"10\,\mathrm{nm}", r"100\,\mathrm{nm}", r"1000\,\mathrm{nm}", r"0.01\,\mathrm{mm}", r"0.1\,\mathrm{mm}", r"1\,\mathrm{mm}")):
        x = X0 + STEP * k
        c.segment((x, y + 0.32), (x, y + 0.12), color=MARK, width=1.1)
        c.label((x, y - 0.1), words, pos="center")
    top = 4.35
    things = (("an atom", 0.25), ("a bacterium", 1000), ("a blood cell", 7000), ("a hair", 1e5), ("a grain", 5e5))
    for words, nm in things:
        c.segment((at(nm), y + 0.36), (at(nm), top - 0.62), color="muted", width=0.7)
        c.text((at(nm), top + (1.25 if nm in (7000, 5e5) else 0.8)), STRUT + words)
    c.circle((at(0.25), top), 0.3, color=PLUS, fill=tint(PLUS, 0.8), width=1.0)
    c.circle((at(0.25), top), 0.05, color=PLUS, fill=PLUS)
    b = at(1000)
    c.rounded_rect(b - 0.42, top - 0.2, b + 0.42, top + 0.2, 0.2, color="#4B7A3A", width=1.0, fill=tint("#4B7A3A", 0.6))
    b = at(7000)
    c.circle((b, top), 0.42, color=PLUS, width=1.0, fill=tint(PLUS, 0.45))
    c.circle((b, top), 0.2, color=None, fill=tint(PLUS, 0.7))
    b = at(1e5)
    c.path([(b - 0.14, top - 0.5), (b + 0.02, top - 0.1), (b - 0.06, top + 0.5), (b + 0.12, top + 0.5), (b + 0.2, top - 0.1), (b + 0.04, top - 0.5)], closed=True, color="#6B4A2A", width=0.8, fill="#A87B4F")
    b = at(5e5)
    c.path([(b - 0.32, top - 0.4), (b + 0.18, top - 0.4), (b + 0.18, top + 0.1), (b - 0.32, top + 0.1)], closed=True, color=MINUS, width=0.9, fill=tint(MINUS, 0.93))
    c.path([(b - 0.32, top + 0.1), (b - 0.12, top + 0.32), (b + 0.38, top + 0.32), (b + 0.18, top + 0.1)], closed=True, color=MINUS, width=0.9, fill=tint(MINUS, 0.97))
    c.path([(b + 0.18, top + 0.1), (b + 0.38, top + 0.32), (b + 0.38, top - 0.18), (b + 0.18, top - 0.4)], closed=True, color=MINUS, width=0.9, fill=tint(MINUS, 0.85))
    for words, nm, colour in (("a wave of X-rays", 0.1, RAY), ("a wave of green light", 500, "#15803D")):
        x = at(nm)
        c.segment((x, y - 0.36), (x, 1.5), color="muted", width=0.7)
        wave(c, x - 0.55, x + 0.55, 1.15, 0.55, 0.22, colour=colour, width=1.8)
        c.text((max(x, 1.45), 0.45), STRUT + words, color=colour)
