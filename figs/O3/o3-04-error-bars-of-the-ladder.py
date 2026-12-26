"""O3, Chapter 4, fig:sup-errors. Twelve acids in the gas with the errors that the NIST collection gives."""

from _o3_04 import GAS, GREY, gas, page, show, tint, words

from chb.figlib import FULL, figure

H = 3.3
ACIDS = ("benzoic acid", "benzenethiol", "acetic acid", "phenol", "cyclopentadiene", "trifluoroethanol", "acetone", "tert-butanol", "ethanol", "methanol", "toluene", "water")


@figure("o3-04-error-bars-of-the-ladder", size=(FULL, H), kind="graph",
        alt="Twelve acids on a level scale from 1400 to 1640 kJ/mol, each with its error. Benzoic acid and benzenethiol overlap, so do acetic acid and phenol, and ethanol, "
            "methanol and toluene. Water stands at 1635 without an error.")
def errors(c):
    page(c, FULL, H)
    at = lambda v: 3.4 + 9.3 * (v - 1400) / 250
    for v in range(1400, 1651, 50):
        c.segment((at(v), 0.95), (at(v), 8.1), color=tint(GREY, 0.7), width=0.5)
        words(c, at(v), 0.62, f"${v}$", "mutedtext")
    c.segment((at(1400), 0.95), (at(1650), 0.95), color="ink", width=0.9)
    words(c, at(1525), 0.2, r"$\Delta H_\mathrm{acid}$ in kJ/mol")
    for k, name in enumerate(ACIDS):
        y = 1.3 + 0.58 * k
        v, e = gas(name)
        words(c, 3.2, y, show(name), pos="left")
        if e:
            c.segment((at(v - e), y), (at(v + e), y), color=GAS, width=1.3)
            for x in (at(v - e), at(v + e)):
                c.segment((x, y - 0.11), (x, y + 0.11), color=GAS, width=1.3)
        c.circle((at(v), y), 0.085, fill=GAS if e else "white", color=GAS, width=1.0)
        if not e:
            words(c, at(v) - 0.2, y, "no error given", "mutedtext", "left")
