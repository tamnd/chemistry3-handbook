"""F4, Chapter 3, fig:sal-prefix-row. The counting words from one to six, each with a molecule."""

from _f4_ions import ion
from _f4_tags import COUNT, page, tag

from chb.figlib import FULL, figure, molecules

ROW = (("carbon-monoxide", "CO", "carbon", "mon", "oxide", 0.9), ("carbon-dioxide", "CO_2", "carbon", "di", "oxide", 0.6),
       ("sulfur-trioxide", "SO_3", "sulfur", "tri", "oxide", 0.62), ("tetrachloromethane", "CCl_4", "carbon", "tetra", "chloride", 1.0),
       ("phosphorus-pentafluoride", "PF_5", "phosphorus", "penta", "fluoride", 1.1), ("sulfur-hexafluoride", "SF_6", "sulfur", "hexa", "fluoride", 1.0))


@figure("f4-03-prefix-row", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="Six molecules, each with its Lewis structure, its formula and its name, with the counting word marked: carbon "
            "monoxide, carbon dioxide, sulfur trioxide, carbon tetrachloride, phosphorus pentafluoride and sulfur "
            "hexafluoride.")
def prefix_row(c):
    page(c, FULL, 2.95)
    for k, (name, sym, first, count, second, w) in enumerate(ROW):
        n = k + 1
        mol = molecules.structure(f"structures/{name}.yaml")
        assert len(mol.atoms) == n + 1
        x, low = 2.25 + 4.5 * (k % 3), 4.35 if k < 3 else 0.3
        ion(c, name, x, low + (1.95 if k < 3 else 2.4), bond=0.78)
        c.label((x, low + (0.95 if k < 3 else 0.95)), rf"\mathrm{{{sym}}}", pos="center")
        long = {"carbon": 1.15, "sulfur": 1.05, "phosphorus": 1.85}[first]
        last = {"oxide": 0.9, "chloride": 1.35, "fluoride": 1.35}[second]
        u = x - (long + w + last + 0.15) / 2
        c.text((u, low + 0.31), r"\strut " + first, pos="right", gap=0)
        u = tag(c, u + long, low, count, w, COUNT)
        c.text((u + 0.08, low + 0.31), r"\strut " + second, pos="right", gap=0)
