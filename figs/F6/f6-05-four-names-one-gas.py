"""F6, Chapter 5, fig:tpo-four-names. Four names for one gas and what each of them claims."""

from _f6_05 import FULL, GREY, LAVOISIER, PRIESTLEY, SCHEELE, SLIP, TODAY, card, figure, page, say


@figure("f6-05-four-names-one-gas", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Four cards. Fire air, used by Scheele: things burn well in it; this is still true. Vital air, used in Paris: animals "
            "live in it; still true. Dephlogisticated air, used by Priestley: it has lost its phlogiston; there is no phlogiston. "
            "Oxygen, used by Lavoisier: it makes acids; many acids have none.")
def four_names_one_gas(c):
    page(c, FULL, 2.3)
    cards = (("fire air", "Scheele", ["things burn", "well in it"], "true", TODAY, SCHEELE), ("vital air", "Paris", ["animals", "live in it"], "true", TODAY, LAVOISIER),
             ("dephlogisticated air", "Priestley", ["it has lost all", "its phlogiston"], "no phlogiston exists", SLIP, PRIESTLEY),
             ("oxygen", "Lavoisier", ["it makes", "each acid"], "not each acid has it", SLIP, LAVOISIER))
    for k, (name, who, claim, now, colour, ink) in enumerate(cards):
        x = 1.71 + 3.35 * k
        card(c, x - 1.6, 0.15, x + 1.6, 5.7, GREY, k=0.97)
        say(c, x, 5.25, rf"\textbf{{{name}}}")
        say(c, x, 4.78, who, color=ink)
        c.segment((x - 1.3, 4.42), (x + 1.3, 4.42), color=GREY, width=0.5)
        say(c, x, 4.0, "it says:", color=GREY)
        say(c, x, 3.5, claim)
        c.segment((x - 1.3, 2.6), (x + 1.3, 2.6), color=GREY, width=0.5)
        say(c, x, 2.18, "today:", color=GREY)
        if colour == TODAY:
            c.path([(x - 0.2, 1.5), (x - 0.05, 1.33), (x + 0.24, 1.72)], color=TODAY, width=2.2)
        else:
            c.segment((x - 0.17, 1.35), (x + 0.17, 1.69), color=SLIP, width=2.2)
            c.segment((x - 0.17, 1.69), (x + 0.17, 1.35), color=SLIP, width=2.2)
        say(c, x, 0.75, now, color=colour)
