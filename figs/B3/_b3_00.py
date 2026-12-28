"""Shared by the figures of the front and back matter of B3: the chapters, what each one uses, and the three ways through the book."""

W = 13.35                                # the width that a figure fills, in centimetres (the page is 13.46)
BLUE, VIOLET, TEAL, OCHRE = "#1E3A8A", "#86198F", "#0F6868", "#B45309"

PARTS = [("The archive", (1, 2, 3)), ("Copy and read", (4, 5, 6, 7, 8, 9)), ("Control and tools", (10, 11, 12, 13, 14))]
TITLES = {1: "The Transforming Principle", 2: "The Double Helix as a Material", 3: "Packing Two Metres", 4: "Replication", 5: "Damage and Repair",
          6: "Transcription", 7: "RNA Processing", 8: "The Genetic Code", 9: "The Ribosome", 10: "Switches", 11: "Cutting, Pasting, Expressing",
          12: "PCR", 13: "Sequencing", 14: "CRISPR"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)

# docs/plan/volumes/B3.md, Section 3.1: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 4: (2,), 5: (4,), 6: (4,), 7: (6,), 8: (7,), 9: (8,), 10: (6,), 11: (2, 4), 12: (4,), 13: (4,), 14: (5, 11, 13)}
PATHS = [("all", set(range(1, 15))), ("protein", {2, 4, 6, 7, 8, 9}), ("laboratory", {1, 2, 4, 11, 12, 13})]
LENT = {"protein": {1}}                                     # Chapter 2 can be read without Chapter 1
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)

__all__ = ["BLUE", "OCHRE", "PARTS", "PATHS", "TEAL", "TITLES", "USES", "VIOLET", "W"]
