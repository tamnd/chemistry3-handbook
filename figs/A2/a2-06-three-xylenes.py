"""A2, Chapter 6, fig:cnm-three-xylenes. The measured carbon spectra of the three dimethylbenzenes (records 526, 554 and 834 of the BMRB, 500 MHz,
CDCl3) from the curves in data/A2/bmrb-carbons, each with the height of its tallest line of the sample. Solvent and spikes in grey."""

from _a2 import page
from _a2_06 import META, ORTHO, PARA, carbon_kinds, curve, draw, mark, trace, words

from chb.figlib import FULL, figure

H = 3.6
SPECTRA = (("1-2-xylene", "1,2-dimethylbenzene", "000526", ORTHO, 0, ()), ("1-3-xylene", "1,3-dimethylbenzene", "000554", META, 0, ((94.7, 93.7), (67.5, 66.5))),
           ("1-4-xylene", "1,4-dimethylbenzene", "000834", PARA, 30, ()))


def tallest(name, shifts):
    x, y = curve(name)
    return max(h for v, h in zip(x, y, strict=True) if any(abs(v - s) < 0.3 for s in shifts))


@figure("a2-06-three-xylenes", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Three measured carbon spectra with the molecule beside each. 1,2-Dimethylbenzene has four lines, 1,3-dimethylbenzene five, 1,4-dimethylbenzene three. Each has three grey teeth of the solvent at 77. "
            "The middle one has two short grey spikes at 94 and 67, the first one downward.")
def xylenes(c):
    page(c, FULL, H)
    for k, (record, name, number, shifts, turn, spikes) in enumerate(SPECTRA):
        y = 6.45 - 2.6 * k
        d = draw(c, record, 1.35, y + 0.85, 0.62, turn)
        kinds = carbon_kinds(d.mol)
        assert len(kinds) == len(shifts)
        mark(c, d, kinds, 0.17)
        base = 0.14 if spikes else 0.0
        trace(c, (3.2, 13.1, y, y + 2.1), number, tallest(number, shifts) * 1.05 / (1 - base), grey=((78, 76), *spikes), ticks=(200, 150, 100, 50, 0) if k == 2 else (),
              axis="shift of the carbon in ppm" if k == 2 else "", base=base, mark=False)
        words(c, 3.2, y + 1.9, name, pos="right", gap=0)
        words(c, 3.2, y + 1.45, f"{len(shifts)} lines", "mutedtext", pos="right", gap=0)
