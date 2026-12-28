"""T3, The kit, fig:t3-kit-matrix. Which lab uses which thing, from Section 7 of docs/plan/volumes/T3.md."""

from _t3 import STRUT, tint

from chb.figlib import FULL, figure

ALL = set(range(1, 13))
GROUPS = [("for the labs on paper and with data", [
              ("paper, pencil, ruler", ALL, "some sheets"), ("calculator", ALL - {2, 12}, "1"), ("a page on a screen, or printed", ALL - {4}, "1"),
              ("paper cards", {1, 3, 4, 5, 8}, "a few; 10; 12; 16; 12"), ("scissors", {1, 3, 4, 5, 8}, "1")]),
          ("for the labs with things of the home", [
              ("table salt", {3, 4}, "10 g; 30 g"), ("washed play sand from a shop", {3, 4}, "100 g; 300 g"), ("cold tap water", {3, 4}, "100 mL; 400 mL"),
              ("clear plastic jars", {3, 4}, "2; 8"), ("wide plastic dish", {3, 4}, "1; 2"), ("paper coffee filter", {3}, "1"), ("safety glasses", {3, 4, 10}, "1 for each person"),
              ("pocket scale or kitchen scale", {3, 4, 10}, "1"), ("dice of 12 mm or more", {9}, "3"), ("clean and empty packs", {10}, "of one week"), ("a bag that you use anyway", {11}, "1")])]
assert set().union(*(ch for _, ch, _ in GROUPS[1][1])) == {3, 4, 9, 10, 11}
for _, rows in GROUPS:
    for name, used, much in rows:
        assert ";" not in much or much.count(";") + 1 == len(used), name
DX, DY = 0.46, 0.40


@figure("t3-00-kit-matrix", size=(FULL, 3.55), aspect="auto", kind="map",
        alt="A table of dots with sixteen rows of things against the twelve chapters. Paper and pencil serve in all chapters, a calculator in all but 2 and 12, and a page on a screen in all but 4. "
            "Cards and scissors serve in 1, 3, 4, 5 and 8. Salt, sand, cold water, plastic jars and a wide dish serve only in 3 and 4, and a coffee filter in 3. "
            "The scale and the safety glasses serve in 3, 4 and 10, dice in 9, clean packs in 10, and a bag in 11.")
def matrix(c):
    for ch in range(1, 13):
        c.text((ch * DX, 0.08), STRUT + str(ch), size="small")
    c.text((6.5 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((13 * DX, 0.08), STRUT + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.6, -(k + 0.7) * DY), STRUT + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, used, much) in enumerate(rows):
            y = -(k + 0.7) * DY
            if i % 2 == 0:
                c.polygon([(-5.7, y - DY / 2), (9.7, y - DY / 2), (9.7, y + DY / 2), (-5.7, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), STRUT + name, pos="left", size="small", gap=0)
            c.text((13 * DX, y), STRUT + much, pos="right", size="small", gap=0)
            for ch in range(1, 13):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.8, 9.8, -(k + 0.3) * DY, 0.78)
