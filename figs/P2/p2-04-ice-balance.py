"""P2, Chapter 4, fig:why-ice-balance. The entropy of the ice, of its surroundings and the total, at three temperatures."""

from _p2_04 import DH_FUS, SURR, ZERO_C

from chb.figlib import FULL, figure, tint

ICE = DH_FUS / ZERO_C


@figure("p2-04-ice-balance", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars at three temperatures for one mole of ice that melts. The ice gains 21.99 joules per kelvin each time. The "
            "surroundings lose 22.83 at minus 10 degrees, 21.99 at 0 degrees and 20.15 at 25 degrees. The totals are minus "
            "0.84, zero and plus 1.84.")
def ice_balance(c):
    c.view(-0.6, 13.2, -29, 32)
    c.segment((0, 0), (13, 0), width=0.8)
    for k, (deg, want) in enumerate(((-10, "−0.84"), (0, "0"), (25, "+1.84"))):
        room = -DH_FUS / (ZERO_C + deg)
        total = ICE + room
        got = f"{total:+.2f}".replace("-", "−") if deg else "0"
        assert got == want
        x = 0.4 + 4.5 * k
        for j, (v, colour, word) in enumerate(((ICE, "accent", f"+{ICE:.2f}"), (room, SURR, f"−{-room:.2f}"), (total, "ink", want))):
            x0 = x + 1.15 * j
            if v:
                c.polygon([(x0, 0), (x0 + 0.95, 0), (x0 + 0.95, v), (x0, v)], fill=tint(colour, 0.45), color=colour, width=0.8)
            c.text((x0 + 0.475, max(v, 0) if v >= 0 else v), word, pos="above" if v >= 0 else "below", gap=2,
                   color=colour if j < 2 else "ink")
        if not k:
            c.text((x + 0.475, ICE / 2), "ice", pos="center")
            c.text((x + 1.625, room - 5.2), "surroundings", pos="center", color=SURR)
        c.text((x + 1.62, 29.5), f"{deg} °C".replace("-", "−"), pos="center", color="muted")
        if deg == 0:
            c.text((x + 2.78, -1), "total", pos="below", color="muted")
