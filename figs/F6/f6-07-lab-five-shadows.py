"""F6, Chapter 7, fig:krl-lab-shadows. The shares of the lab as dots, each column in steps of its own brick."""

from _f6_07 import FULL, GREY, INKS, SLIP, SHARE, figure, page, say, tint


LAB = ("hydrogen", "oxygen", "chlorine", "phosphorus vapour", "hydrogen chloride", "water", "ammonia", "phosphorus hydride", "carbon monoxide", "carbon dioxide", "ethene",
       "propene", "diethyl ether", "arsenic(III) chloride", "phosphorus(III) chloride")
COLUMNS = (("hydrogen", 1), ("oxygen", 16), ("carbon", 12), ("chlorine", 35.5), ("phosphorus", 32))
DOTS = {e: sorted(v for n, v in SHARE[e] if n in LAB) for e, _ in COLUMNS}
assert [len(DOTS[e]) for e, _ in COLUMNS] == [8, 5, 5, 4, 3]


@figure("f6-07-lab-five-shadows", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Six columns with lines at whole steps. Hydrogen: steps of 1, dots at 1, 2, 3, 4, 6 and 10. Oxygen: steps of 16, dots at 1 "
            "and 2. Carbon: steps of 12, dots at 1, 2, 3 and 4. Chlorine: steps of 35.5, dots at 1, 2 and 3. Phosphorus: steps of "
            "32, two dots at 1 and one a little under 4, in orange. The sixth column is empty and has a question mark.")
def lab_five_shadows(c):
    page(c, FULL, 3.0)
    Y = lambda n: 1.35 + 0.5 * n
    for k in range(6):
        x0 = 0.55 + 2.2 * k
        x1 = x0 + 1.75
        for n in range(11):
            c.segment((x0, Y(n)), (x1, Y(n)), color=GREY if n == 0 else tint(GREY, 0.65), width=1.2 if n == 0 else 0.5)
            if k == 0 and n % 2 == 0:
                say(c, x0 - 0.12, Y(n), str(n), pos="left", color=GREY)
        if k == 5:
            say(c, (x0 + x1) / 2, 4.0, "?", size="Large", color=GREY)
            say(c, (x0 + x1) / 2, 0.9, "yours", color=GREY)
            c.segment((x0 + 0.2, 0.3), (x1 - 0.2, 0.3), color=GREY, width=0.8)
            continue
        name, brick = COLUMNS[k]
        ink = INKS[{"hydrogen": "H", "oxygen": "O", "carbon": "C", "chlorine": "Cl", "phosphorus": "P"}[name]]
        values = DOTS[name]
        for v in sorted(set(values)):
            m = values.count(v)
            clean = abs(v / brick - round(v / brick)) < 1e-9
            for q in range(m):
                c.circle(((x0 + x1) / 2 + 0.3 * (q - (m - 1) / 2), Y(v / brick)), 0.12, n=24, color=ink if clean else SLIP, fill=ink if clean else "white", width=1.6)
        say(c, (x0 + x1) / 2, 0.9, name, color=ink)
        say(c, (x0 + x1) / 2, 0.4, f"step {brick:g}", color=GREY)
        if name == "phosphorus":
            say(c, (x0 + x1) / 2, Y(4) + 0.3, "124", color=SLIP)
    say(c, 0.05, 7.0, "steps from the floor", pos="right", color=GREY)
