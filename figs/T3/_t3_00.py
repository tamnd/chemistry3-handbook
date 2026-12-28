"""Shared by the figures of the front and back matter of T3: the chapters, what each one uses, the ways through the book, and the
milestone of Chapter 10."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "T3-green-chemistry"

PARTS = [("Ask before you make", (1, 2, 3, 4, 5, 6)), ("The product after the sale", (7, 8, 9)), ("The whole life", (10, 11, 12))]
TITLES = {1: "What Went Wrong", 2: "Hazard and Exposure", 3: "Counting Atoms", 4: "Solvents", 5: "Catalysts before Reagents", 6: "Energy",
          7: "Carbon that Grows", 8: "Designed to Disappear", 9: "Designed to Be Less Toxic", 10: "Life Cycle Assessment",
          11: "A Fair Comparison", 12: "Greenwash and Rules"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 13)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/T3.md: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (1, 2, 3), 8: (1, 2, 3), 9: (1, 2, 3), 10: (3, 4, 6), 11: (10,), 12: (2, 8, 9, 11)}
PATHS = [("all", set(range(1, 13))), ("laboratory", {2, 3, 4, 5, 6, 9, 10}), ("shop", {1, 2, 7, 8, 10, 11, 12})]
PARTLY = {("laboratory", 9), ("laboratory", 10), ("shop", 7), ("shop", 8)}      # 9.4; 10.1 and 10.6; 7.1; 8.1 and 8.2
SKIPS = {("laboratory", 2, 1), ("laboratory", 9, 1), ("shop", 7, 3), ("shop", 8, 3), ("shop", 10, 3), ("shop", 10, 4), ("shop", 10, 6), ("shop", 12, 9)}
for _name, _path in PATHS:
    for _n in _path:
        for _u in USES.get(_n, ()):
            assert _u in _path or (_name, _n, _u) in SKIPS, (_name, _n, _u)


def road(goes_in, steps, solvent, product=206.3, step=0.90, back=0.80):
    """(waste without solvent, solvent that is lost) in kg for one kilogram of product, from the table of lab:lca-two-routes."""
    return goes_in / product / step**steps - 1, solvent * (1 - back)


OLD, NEW = road(515.0, 6, 30), road(266.3, 3, 12)
assert [round(x, 2) for x in (*OLD, sum(OLD), *NEW, sum(NEW))] == [3.70, 6.0, 9.70, 0.77, 2.4, 3.17]

__all__ = ["CONTENT", "NEW", "OLD", "PARTLY", "PARTS", "PATHS", "TITLES", "USES"]
