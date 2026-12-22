"""F1, Chapter 8, fig:vec-crystal-file. The lines of the crystal file of ice that place an oxygen atom, and what each one says."""

import csv
import os

from _f1_08 import FIRST, ROOT, SECOND, SUM

from chb.figlib import FULL, figure, tint

FOLDER = os.path.join(ROOT, "data", "F1", "cod-1538173-ice", "extract")
LINES = (("_cell_length_a", "4.506", "first edge of the box, in Å", FIRST),
         ("_cell_length_b", "4.506", "second edge", FIRST),
         ("_cell_length_c", "7.346", "third edge", FIRST),
         ("_cell_angle_alpha", "90", "angle of second and third edge", SECOND),
         ("_cell_angle_beta", "90", "angle of first and third edge", SECOND),
         ("_cell_angle_gamma", "120", "angle of first and second edge", SECOND),
         ("O1", "0.3333 0.6667 0.0618", "oxygen, in shares of the edges", SUM))


@figure("f1-08-crystal-file", size=(FULL, 2.3), kind="drawing",
        alt="Seven lines of a crystal file. Three edges: 4.506, 4.506 and 7.346 angstrom. Three angles: 90, 90 and 120 degrees. "
            "One oxygen atom at 0.3333, 0.6667 and 0.0618. Beside each line a few words say what it means.")
def crystal_file(c):
    with open(os.path.join(FOLDER, "cell.csv")) as f:
        values = {r["name"]: r["value"] for r in csv.DictReader(f)}
    with open(os.path.join(FOLDER, "atoms.csv")) as f:
        atoms = {r["label"]: " ".join(r[k] for k in "xyz") for r in csv.DictReader(f)}
    c.fixed = 1.0
    c.polygon([(0, 0.05), (6.3, 0.05), (6.3, 5.25), (0, 5.25)], fill="#F6F4EE", color="muted", width=0.7)
    for i, (name, value, words, colour) in enumerate(LINES):
        assert (values | atoms)[name] == value
        y = 4.8 - 0.7 * i - (0.1 if i > 5 else 0)
        c.label((0.25, y), r"\texttt{" + name.replace("_", r"\_") + "}", pos="right", math=False, gap=0)
        c.label((3.35 if i < 6 else 1.2, y), r"\texttt{" + value + "}", pos="right", math=False, gap=0, color=colour)
        c.segment((6.3, y), (6.7, y), color=colour, width=1.0)
        c.text((6.8, y), words, pos="right", gap=0, color=colour)
