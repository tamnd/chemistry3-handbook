"""F4, Chapter 2, fig:sym-scale. The groups of substances in data/F4/f4-names whose molar masses lie less than 0.05 g/mol apart."""

import csv
import os

from _f4_signs import COUNT, MARK, PLUS, STRUT, mass, page

from chb.figlib import FULL, figure

HERE = os.path.dirname(__file__)
WORDS = {"20": "carbon dioxide", "19": "laughing gas", "38": "acetone", "25": "butane, 2-methylpropane", "33": "acetic acid", "60": "urea",
         "30": "propan-2-ol", "31": "glycerol", "44": "toluene", "42": "(--)-carvone, (+)-carvone", "54": "glucose", "48": "aspirin",
         "52": "theobromine"}


def groups():
    """The groups as lists of (mass, number), each group in the order of the masses."""
    with open(os.path.join(HERE, "..", "..", "data", "F4", "f4-names", "extract", "substances.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if not set(r["formula"]) & set("*[")]
    m = sorted((round(mass(r["formula"]), 3), r["no"]) for r in rows)
    out = [[m[0]]]
    for x in m[1:]:
        if x[0] - out[-1][-1][0] < 0.05:
            out[-1].append(x)
        else:
            out.append([x])
    return [g for g in out if len(g) > 1]


GROUPS = groups()
assert [len(g) for g in GROUPS] == [2, 3, 3, 2, 2, 3] and max(g[-1][0] - g[0][0] for g in GROUPS) < 0.05


@figure("f4-02-scale-cannot-tell", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Six lines, each 0.05 g/mol wide, with points for the substances. From 44.009: carbon dioxide at 0 and laughing gas at 0.004. From "
            "58.080: acetone, and butane with 2-methylpropane at 0.044. From 60.052: acetic acid, urea at 0.004, propan-2-ol at 0.044. From "
            "92.094: glycerol, and toluene at 0.047. From 150.221: the two carvones at one point. From 180.156: glucose, aspirin at 0.003 and "
            "theobromine at 0.011.")
def scale_cannot_tell(c):
    page(c, FULL, 3.1)
    left, wide = 2.3, 8.7
    for k in range(6):
        x = left + wide * k / 5
        for i in range(6):
            c.segment((x, 6.7 - 1.1 * i), (x, 6.86 - 1.1 * i), color="muted", width=0.8)
        c.text((x, 0.65), STRUT + (f"0.0{k}" if k else "0"), color="mutedtext")
    c.text((left + wide / 2, 0.2), STRUT + "distance from the lightest of the group, g/mol", color="mutedtext")
    for k, g in enumerate(GROUPS):
        y = 6.78 - 1.1 * k
        c.segment((left, y), (left + wide, y), color="muted", width=1.0)
        c.text((left - 0.3, y), STRUT + f"from {g[0][0]:.3f}", pos="left", gap=0)
        at = {}
        for m, no in g:
            at.setdefault(round(m - g[0][0], 3), []).append(no)
        for i, (d, nos) in enumerate(at.items()):
            x = left + wide * d / 0.05
            words = next(WORDS[n] for n in nos if n in WORDS)
            two = len(nos) == 2
            c.circle((x, y), 0.1, fill=COUNT if two else PLUS, color=COUNT if two else PLUS, width=0.5)
            up = i % 2 == 0
            c.text((x - 0.1 if i == 0 or d < 0.03 else x + 0.1, y + (0.32 if up else -0.32)), STRUT + words, pos="right" if d < 0.03 else "left" if d > 0.045 else "center",
                   gap=0, color=COUNT if two else MARK)
