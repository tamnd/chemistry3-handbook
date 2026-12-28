---
title: Who Holds Oxygen?
---

Imagine a room with many metals and too little oxygen. Whoever holds it hardest gets it, and the others stay as they are. A planet with a core is this room after the last deal.

## A ladder of oxides {#sec:gds-ladder}

To compare metals fairly we give each of them the same thing: one mole of oxygen atoms. How low does the Gibbs energy fall when the oxide forms? P3 used this scale to find out who takes oxygen from whom (@sec:cou-order-of-metals). There it was about furnaces. Here it is about a planet.

::: example ex:gds-ladder (For one mole of oxygen atoms)
*The Gibbs energy of formation of $\ce{Al2O3}$ is −1582.3 kJ/mol, that of $\ce{SiO2}$ −856.3 and that of $\ce{NiO}$ −211.1 [@robie1995]. Who holds oxygen hardest?*

Divide by the number of oxygen atoms in the formula:

| Oxide | $\Delta_\mathrm{f} G^\circ$ in kJ/mol | Oxygen atoms | For one mole of O |
| :--- | ---: | ---: | ---: |
| $\ce{Al2O3}$ | −1582.3 | 3 | −527 |
| $\ce{SiO2}$ | −856.3 | 2 | −428 |
| $\ce{NiO}$ | −211.1 | 1 | −211 |

: Three oxides at 25 °C.

Aluminium holds it hardest, then silicon, then nickel.

*Test it.* Does aluminium take the oxygen away from nickel oxide? For one mole of O atoms the change is $-527 - (-211) = -316$ kJ. It is far below zero, so yes. And the other way round it would be $+316$, so never by itself.
:::

@fig:gds-ladder has seventeen oxides on one ladder. The violet line in the middle is iron.

::: figure fig:gds-ladder {fig=e4-02-ladder-of-oxides width=1}
Gibbs energy of formation of oxides at 25 °C, for one mole of oxygen atoms, computed from the tables of Robie and Hemingway [@robie1995]. A low place means that oxygen is held hard. Iron divides the ladder.
:::

Look at who stands *below* iron: calcium, magnesium, aluminium, uranium, titanium, silicon, sodium, manganese, chromium, potassium and zinc. All of them take their oxygen from iron oxide. So they are in the rock, and they are green in the table of the last section, manganese and chromium with a hatch. Only zinc is not, and we come to it soon.

*Above* iron are cobalt, nickel, lead, copper and mercury. As long as there is metallic iron nearby, they lose their oxygen to it. And gold? It is not on the ladder at all. Its oxides are unstable, so gold and oxygen do better apart [@wikipediagoldschmidt2026]. Gold is in the metal because nothing in the rock holds it.

On the web you can do it yourself in @fig:gds-who-gives-up. Choose a metal, and see whether its oxide survives next to iron.

::: figure fig:gds-who-gives-up {fig=e4-02-who-gives-up-oxygen width=1 interactive=who-gives-up-oxygen}
A metal oxide beside metallic iron. Left, a metal below iron on the ladder, which keeps its oxygen. Right, one above iron, which gives it up. On the web you choose the metal.
:::

## The Earth has too little oxygen {#sec:gds-too-little-oxygen}

*Too little oxygen? It is the second most common element of the Earth!* Let us do the sum, with the recipe of Chapter 1 (@sec:wtc-one-in-a-million) for 100 g of Earth.

They contain 1.921 mol of oxygen atoms. Now the strong ones come first and take what they need. One atom of calcium or magnesium takes one oxygen, two atoms of aluminium take three, and silicon takes two:

| Metal | Amount in mol | Oxygen that it takes, in mol |
| :--- | ---: | ---: |
| magnesium | 0.649 | 0.649 |
| silicon | 0.558 | 1.116 |
| aluminium | 0.0589 | 0.088 |
| calcium | 0.0417 | 0.042 |
| *together* | | 1.895 |

: The oxygen bill of 100 g of the whole Earth, from the recipe of Sossi and others [@sossi2025]. The other strong metals are rare and are left out.

There remain $1.921 - 1.895 = 0.026$ mol. And now iron stands at the door with 0.585 mol. It gets nearly nothing. *So most of the iron must stay metal, and this is why the Earth has a core.*

Be careful with the 0.026. It is a small difference of two large numbers. If one of them is wrong by one percent, it nearly doubles or nearly vanishes. In truth the rocks of the Earth hold about 13 percent of the iron. Perhaps some silicon went into the core without its oxygen, as you heard in @sec:wtc-light-part. But the main result stands firm. The oxygen is enough for the strong ones, and it is far from enough for iron.

You can play with this thought. For all its iron the Earth misses $0.585 - 0.026 = 0.559$ mol, so with 30 percent more oxygen all iron would be in the rocks, and there would be no core. In the other direction two percent are enough: with so much less there would be hardly any iron in the rocks, no red soil and no iron ore. The colour of a planet is a matter of its oxygen budget.

## Nickel changes sides {#sec:gds-nickel-changes-sides}

Now we go from "who" to "how much". Hot metal and hot stone lie side by side, and iron meets nickel oxide:

$$ \ce{Fe + NiO -> FeO + Ni} . $$ {#eq:gds-nickel}

::: figure fig:gds-nickel-changes {fig=e4-02-nickel-changes-side width=1}
Before and after, with atoms. Above is melted stone, below it is metal. An atom of iron goes up and takes over the oxygen. The nickel goes down. The numbers of all atoms stay the same.
:::

::: example ex:gds-nickel-at-1000 (How much nickel is left in the stone?)
*At 1000 °C the energies of formation are −126.3 kJ/mol for $\ce{NiO}$ and −181.1 for iron oxide [@robie1995]. Which share of the nickel stays in the stone?*

The reaction of @eq:gds-nickel has

$$ \Delta G = \qty{-181.1}{} - (\qty{-126.3}{}) = \qty{-54.8}{kJ/mol} . $$

All four are pure here, so this is the standard value that sets $K$. With 1273 K it gives $\Delta G/(RT) = -5.18$ and

$$ K = e^{\qty{5.18}{}} = \qty{177}{} . $$

*What does 177 mean?* The ratio of nickel to iron is 177 times larger in the metal than in the stone. The core has 5.8 g of nickel for 87.5 g of iron, or 0.063 atoms of nickel for each atom of iron. So the stone should have $0.063/177 = 0.00036$. With 6.3 percent iron in the rock of the Earth this makes 24 ppm of nickel.

*Test it.* At 25 °C the same sum gives $\Delta G = \qty{-33.8}{kJ/mol}$ and a $K$ of nearly a million. In the cold the choice is much sharper, as always (@eq:far-gibbs-constant). But in the cold nothing moves.
:::

The sum treats both the metal and the stone as ideal mixtures. That is rough, but it tells us what to expect: 24 ppm. *And what do we find?* The rock of the whole Earth, mantle and crust together, has 1860 ppm [@sossi2025]. That is nearly eighty times too much.

A small error does not make a factor of eighty. Do you give up the ladder now? You do not have to. We put in 1000 °C and normal pressure, and nobody has promised us that the core of the Earth formed there. The authors of the recipe also computed what happens when metal and stone part at 3150 K and 40 gigapascal, deep in a melted Earth. Then the rock keeps 1881 ppm of nickel and 8.3 percent of iron oxide [@sossi2025]. Found are 1860 ppm and 8.1 percent.

So the nickel that should not be there is a thermometer. It tells us that the core was made in a place so hot and so deep that the choice was less sharp.

## Two doors {#sec:gds-two-doors}

One thing does not fit yet, and maybe you have noticed it. The crust has 75 ppm of nickel, and the rock of the whole Earth 1860. Where are the others?

They are in the mantle. The metal took the first part. But later, when the mantle melted a little and the melt rose to form the crust, most of the nickel stayed below in the solid crystals. So there are *two doors*, and the table says how much came through each of them.

| What remains | First door: not in the core | Second door: not left in the mantle | Both together |
| :--- | ---: | ---: | ---: |
| nickel | 1 of 17 | 1 of 87 | 1 of 1450 |
| gold | 1 of 245 | 2 of 3 | 1 of 364 |
| iron | 1 of 8 | 1 of 4 | 1 of 32 |
| magnesium | nearly all | 1 of 35 | 1 of 40 |

: How much remains, each time measured against aluminium. The first column compares the rock of the whole Earth with the chondrite, and the second one the crust with the rock of the Earth. Computed from [@sossi2025; @lodders2025; @parker1967; @blanchard2026].

Multiply along a line, and you get the last column, apart from the rounding. For gold the metal was the main door. For magnesium it was the mantle, and with the core it had nearly nothing to do. For nickel it was both, and the *second* door was the narrower one.

This is a warning. A low factor in the crust does not prove that something is in the core. The factor counts what is missing, and you need a second sample, one from the mantle, before you can say through which door it went. Why crystals keep nickel is the story of Chapter 3.

::: check chk:gds-first-oxygen
@fig:gds-check-first shows three metals and their oxides. In a closed vessel there is one mole of each metal, and only one and a half moles of oxygen atoms.

1. Who gets the oxygen, and how much?
2. Which metals can you still find as metals at the end?
3. You add another half mole of oxygen atoms. Who takes it?
4. Would the answer change if the poorest metal were twenty times as heavy?

::: figure fig:gds-check-first {fig=e4-02-check-which-metal-first width=1}
Three metals on the ladder, and the oxygen that is there. Each metal can take one atom of oxygen for each of its own atoms.
:::
:::

You can now say who gets the oxygen and who sits without. *But zinc and lead are in neither the core nor the granite. Who has taken them?*
