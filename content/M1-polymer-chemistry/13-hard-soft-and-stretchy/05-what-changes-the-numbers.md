---
title: What changes the numbers
---

The two temperatures belong to a plastic, but somebody can move them. Whoever makes a plastic has five handles. For each one you can foretell the direction with one question: *does it make it easier or harder for a piece of the chain to move?*

## Groups at the side {#sec:hrd-side-groups}

::: figure fig:hrd-side-groups {fig=m1-13-side-groups width=1}
The glass transition of four polymers with the same chain of carbon atoms and different groups on it. The larger and stiffer the group, the higher the number. Rounded values from a table [@wikipediaglasstransition2026].
:::

A chain with only hydrogen atoms turns easily, and polyethylene has its transition at about −100 °C. A methyl group at each second carbon atom brings it to about 0 °C. A ring brings it to about 95 °C, and the two groups of acrylic glass to about 105 °C. A large group must push its neighbours away before the chain can turn.

Size is not all. The chlorine atom of PVC is about as large as a methyl group, and the transition is at about 80 °C and not at 0. The bond from carbon to chlorine is polar, and polar groups on neighbouring chains hold each other.

A chain with rings *in* it is stiff too. PET and polycarbonate have flat rings in the chain, with 70 and 145 °C.

## Small guests {#sec:hrd-small-guests}

A pipe and a raincoat can be of the same polymer. Both are PVC. In the raincoat there is a second substance, made of small molecules that go between the chains and keep them apart. Such a softener has the name *plasticizer*, and Chapter 14 has more on it.

::: figure fig:hrd-small-guests {fig=m1-13-small-guests width=1}
Left: chains of PVC hold each other at their polar places. Right: small molecules stand between them, and the pieces of the chains can move. A drawing.
:::

| Softener, percent of the mass | Stiffness, MPa | Longest stretch before it breaks |
| ---: | ---: | --- |
| 0 | 900 | less than 15 percent |
| 25 | 69 | 225 percent |
| 33 | 12 | 295 percent |
| 44 | 3.4 | 400 percent |

Table: PVC with more and more of one softener, diisononyl phthalate [@wikipediapvc2026]. The stiffness is that of a strip that is bent.

The stiffness falls by a factor of 260, and no bond of the chain was changed. The guests bring the glass transition from above the room to below it. But they are only guests. They can go out again, into the air or into a liquid, and then the raincoat gets stiff and cracks. Some guests of this kind also harm the body, and their use in toys is limited by law. A *built-in* guest cannot leave: a second monomer in the chain does the same work, as Chapter 9 shows.

Water does it too. Dry nylon 6 has its transition at 47 °C. Nylon takes up a few percent of water from the air, and the water softens it.

## The length of the chain {#sec:hrd-length}

A chain has two ends, and an end has only one neighbour in the chain. It moves more easily than a piece in the middle. So many ends make a tangle soft, and short chains have many ends. The number of ends in a gram is proportional to $1/M_\mathrm{n}$. The simplest guess is a straight line in this quantity:
$$ T_\mathrm{g} = T_\infty - \frac{K}{M_\mathrm{n}}. $$ {#eq:hrd-length}

Here $T_\infty$ is the number for endless chains. The guess has the name Flory-Fox equation [@wikipediafloryfox2026].

::: figure fig:hrd-length-lifts-the-glass {fig=m1-13-length-lifts-the-glass width=1}
The glass transition of a polycarbonate from carbon dioxide against its number average. Four measured samples [@striker2026]. The curve is @eq:hrd-length with 87.5 °C and 66 °C·kg/mol, which we fitted to the four points.
:::

A group in Oxford measured four samples of one polycarbonate, one that is made from carbon dioxide [@striker2026]. The number averages were 9.3, 16, 37 and 76 kg/mol, and the transitions were at 81, 82, 86 and 87 °C. So from the shortest to the longest sample the chains get eight times longer, and the transition moves by 6 degrees. Then it hardly moves any more.

::: example ex:hrd-which-average (Which average?)
Which average belongs into @eq:hrd-length, and what does the line foretell for chains of 4 kg/mol?

The effect comes from the ends, and each chain has two ends, whether it is long or short. So the *number* of chains counts, and the number average is the right one. With 4 kg/mol the equation gives $87.5 - 66/4 = 71$ °C.

This is a guess outside of the measured range. The formula is a model, and only four points speak for it here.
:::

The melting temperature goes the same way, and for the same reason: an end is a fault in a crystal.

Strength needs length still more. A glass holds together because its chains are wound round each other. Chains that are too short are not. In the same paper the longest sample was mixed with more and more of the shortest one (@fig:hrd-strength-with-length). The work that broke it fell from 3.7 to 1.1 MJ/m³ when half of it was short, and the transition moved by only 3 degrees. So a plastic can lose its strength before its softening tells you anything.

::: figure fig:hrd-strength-with-length {fig=m1-13-strength-with-length width=1}
The work that breaks one cubic metre of a plastic, against the share of short chains in it. Long chains have 76 kg/mol and short ones 9.3. The bars show the scatter that the paper gives. Measured [@striker2026].
:::

## Speed and ties {#sec:hrd-speed-and-ties}

**Slow cooling** gives the chains time to fold. More crystals form, and the plates are thicker. The plastic gets denser, stiffer and more milky. @ex:hrd-one-sample-two-densities has a pair of numbers for it. The glass transition moves only by a few degrees, and to the lower side, since a slow tangle finds better places.

**Ties** lift the glass transition when there are many of them, because each tie takes away freedom from its neighbours.

::: figure fig:hrd-sulfur-lifts-the-glass {fig=m1-13-sulfur-lifts-the-glass width=1}
The glass transition of rubber against the sulfur that is bound in it. Measured points [@bekkedahl1934]. From 0 to 2 percent there is no change that he could see.
:::

| Handle | Glass transition | Crystals |
| --- | --- | --- |
| large or stiff side groups | up | fewer, if they stand by chance |
| polar groups | up | their melting temperature goes up |
| softener or water between the chains | down | hardly changed, since guests do not fit into them |
| longer chains | up, and then no more | slower to form |
| slow cooling | a little down | more of them, and thicker |
| ties | up, if there are many | fewer or none |

Table: Six handles and their directions. Each row is a rule with exceptions.

::: figure fig:hrd-check-direction {fig=m1-13-check-direction width=0.95}
Three pairs of samples. In each pair one thing is different.
:::

::: check chk:hrd-what-changes
1. For each pair of @fig:hrd-check-direction: which sample has the higher glass transition, and why?
2. A sample of the polymer of @fig:hrd-length-lifts-the-glass has a transition at 84 °C. What is its number average by @eq:hrd-length?
3. An old raincoat of PVC has become stiff. Did its chains get longer? What else can it be, and how could a scale decide?
4. A firm wants a plastic that is clear and stays stiff at 120 °C. Which of the ten plastics of @fig:hrd-map-of-two-temperatures can it take?
:::
