"""P1, Chapter 7, fig:per-new-electron-inside. Where the new electron goes: from sulfur to chlorine, and from samarium to europium."""

from _p1_07 import ACC, WARM, measured, tint

from chb.figlib import WIDE, figure


def shells(symbol):
    held = measured(symbol)
    return [sum(n for k, n in held.items() if k[0] == str(i)) for i in range(1, 1 + max(int(k[0]) for k in held))]


@figure("p1-07-new-electron-inside", size=(WIDE, 2.2), kind="drawing",
        alt="Two atoms as rings of shells. Chlorine has 2, 8 and 7 electrons, and the outer shell is coloured, because the new electron is there. Europium has 2, 8, 18, 25, 8 and 2, and the fourth shell is coloured, two shells below the surface.")
def new_electron_inside(c):
    assert shells("S") == [2, 8, 6] and shells("Cl") == [2, 8, 7] and shells("Sm") == [2, 8, 18, 24, 8, 2] and shells("Eu") == [2, 8, 18, 25, 8, 2]
    for x0, name, before in ((0, "Cl", "S"), (9.0, "Eu", "Sm")):
        now, old = shells(name), shells(before)
        grown = next(i for i, (a, b) in enumerate(zip(now, old, strict=True)) if a != b)
        r = [0.62 + 0.52 * i for i in range(len(now))]
        for i in reversed(range(len(now))):
            c.circle((x0, 0), r[i], fill=tint(WARM, 0.45) if i == grown else tint(ACC, 0.9 - 0.12 * (len(now) - 1 - i)), color="ink", width=0.5)
        c.point((x0, 0), r=2)
        for i, n in enumerate(now):
            c.text((x0, r[i] - 0.25), str(n), pos="center", size="small")
        c.text((x0 + r[-1] + 0.25, 0.25), f"{before} to {name}", pos="right")
        c.text((x0 + r[-1] + 0.25, -0.3), f"shell {grown + 1} grows", pos="right", color=WARM)
    c.view(-1.9, 15.4, -3.35, 3.35)
