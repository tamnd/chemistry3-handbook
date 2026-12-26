"""P5, The kit, fig:p5-kit-matrix. Which lab uses which thing, from Section 7 of docs/plan/volumes/P5.md."""

from _p5 import STRUT, tint

from chb.figlib import FULL, figure

GROUPS = [("for the labs on paper", [
              ("paper, pencil, ruler", set(range(1, 9)) | set(range(11, 15)), "some sheets"), ("scissors", {1, 4, 7, 13, 14}, "1"), ("calculator", {1, 2, 3, 6, 11, 12}, "1"),
              ("dice", {5, 13}, "2; 1"), ("coins, three of one kind", {5}, "3"), ("paper cards", {1, 11, 14}, "14; 30; 11")]),
          ("for the two labs on the table", [
              ("the box with the film, from P1", {9}, "1"), ("LED room lamp with a white cover", {9}, "1"), ("green leaf of a salad", {9}, "2"),
              ("thick drinking glass, no stem", {10}, "1"), ("wooden spoon, folded towel", {10}, "1 each"), ("phone with a free app", {10}, "1")])]
assert set().union(*(ch for _, rows in GROUPS for _, ch, _ in rows)) == set(range(1, 15))
DX, DY = 0.46, 0.42


@figure("p5-00-kit-matrix", size=(FULL, 2.95), aspect="auto", kind="map",
        alt="A table of dots with twelve rows of things against the fourteen chapters. Paper and pencil serve in all chapters except 9 and 10. Scissors serve in 1, 4, 7, 13 and 14, a calculator in 1, 2, 3, 6, 11 and 12, dice in 5 and 13, "
            "coins in 5, and cards in 1, 11 and 14. The box with the film, a covered lamp and a leaf serve only in 9. A thick glass, a wooden spoon with a towel, and a phone serve only in 10.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), STRUT + str(ch), size="small")
    c.text((7.5 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), STRUT + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.6, -(k + 0.7) * DY), STRUT + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, used, much) in enumerate(rows):
            y = -(k + 0.7) * DY
            if i % 2 == 0:
                c.polygon([(-5.7, y - DY / 2), (9.2, y - DY / 2), (9.2, y + DY / 2), (-5.7, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), STRUT + name, pos="left", size="small", gap=0)
            c.text((15 * DX, y), STRUT + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.8, 9.3, -(k + 0.3) * DY, 0.78)
