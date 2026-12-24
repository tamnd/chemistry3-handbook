---
title: What a Soil Holds
---

## Dirt is a building {#sec:mvl-grain}

In a school laboratory red water runs through a glass pipe with clean sand, and it comes out red below. Then it runs through a pipe with black earth, and it comes out much paler. What did the earth do?

It did not work like a sieve. The molecules of the ink are ten thousand times smaller than the gaps between the grains. They were not stopped. They were *held*.

::: figure fig:mvl-soil-grain {fig=e2-02-soil-grain width=1}
A piece of soil as large as the head of a pin, seen from the side. Grains of sand and clay, a brown skin of dead plants on them, a film of water, and air in the gaps. A drawing, not to scale.
:::

Look at @fig:mvl-soil-grain. A soil has four parts. There are the *minerals*: large grains of sand, and clay in thin plates, much smaller than a cell. There is the *organic matter*: what is left of roots, leaves and small animals after others have eaten from them. It is brown or black, it holds the grains together, and in most fields it is only a few percent of the mass. There is *water* as a film on all of it. And there is *air*.

For a molecule from outside, each part is an offer. In the water it can swim. In the air it can fly. The organic matter is a tangle of long carbon chains and rings, and for a molecule without charge it is much like octanol. And the clay has charges on its plates.

When a molecule leaves the water and stays at a solid or in it, we call this **sorption**. The word leaves open how it is held. It can sit on a surface, or it can go into the brown tangle as into a sponge. For the account we need only one number.

$$ K_\mathrm{d} = \frac{\text{amount in one kilogram of the dry soil}}{\text{amount in one litre of the water in it}} $$ {#eq:mvl-kd}

It is a partition coefficient again. A solid is weighed and not poured, and so it has the unit L/kg. Read it as: *one kilogram of soil holds as much as so many litres of water.*

::: figure fig:mvl-held-and-free {fig=e2-02-held-and-free width=1}
The same soil with two substances. Left: a molecule that is held, with one in the water for each nine at the grain. Right: a molecule that is hardly held. At each moment some let go and some are caught. A drawing with counted dots.
:::

## It is the brown part {#sec:mvl-organic-carbon}

Two farmers send in their soils. The one from the dune holds little of a substance, and the one from the moor holds a hundred times more. Must every soil on earth be measured with every substance? That would be some million experiments.

There is a short way. For molecules without a charge it hardly matters which sand and which clay a soil has. What counts is how much organic matter there is. In 1979 Chiou and his colleagues explained it: the molecules do not sit on the surface of the grains. They dissolve in the organic matter, as they would dissolve in a liquid like octanol [@chiou1979]. Twice as much of the brown part, twice as much is held.

::: law law:mvl-organic-carbon (The brown part holds it) {evidence=lab:mvl-cloth-holds-back lean="none: an empirical rule"}
For a molecule without a charge, in a soil that is not too poor in organic matter,
$$ K_\mathrm{d} = f_\mathrm{oc}\,K_\mathrm{oc}, $$ {#eq:mvl-koc}
where $f_\mathrm{oc}$ is the share of organic carbon in the dry soil, and $K_\mathrm{oc}$ is a property of the molecule: litres of water for each kilogram of organic carbon.
:::

So the million experiments fall apart into two short lists. One has a number for each soil, and the other one has a number for each molecule.

::: example ex:mvl-ddt-soil (DDT in a field)
A field has 2 percent organic carbon. For DDT the profile of the ATSDR gives $\log K_\mathrm{oc} = 5.18$ [@atsdrddt2022]. How much does the soil hold?

A guess first: $10^{5}$ times one fiftieth, some thousand.

The sum: $K_\mathrm{oc} = 10^{5.18} = 151{,}000$ L/kg, and $K_\mathrm{d} = 0.02 \times 151{,}000 = 3000$ L/kg.

*What this means:* one kilogram of this earth, two handfuls, holds as much DDT as three cubic metres of water. In a litre of the field there are 1.35 kg of dry soil and perhaps 0.3 L of water. The soil then has $1.35 \times 3030 = 4090$ parts for each 0.3 parts in the water. Seven molecules in 100,000 swim. All others are held.
:::

::: figure fig:mvl-more-carbon {fig=e2-02-more-carbon-holds-more width=1}
What a kilogram of soil holds, against its share of organic carbon, for DDT and for benzene. Both scales go in powers of ten. Computed with @eq:mvl-koc from the values of $K_\mathrm{oc}$ in the profiles [@atsdrddt2022; @atsdrbenzene2024].
:::

*What follows for the rain.* Rain seeps down through the soil, and the molecule can move only in the moments in which it swims. If it swims for one ten-thousandth of its time, it moves ten thousand times more slowly than the water. The factor is $1 + 1.35 \times 3030/0.3$, about 14,000. Say that the water sinks by 40 centimetres in a year. Then the DDT sinks by three hundredths of a millimetre. The profile says the same with other words: DDT hardly goes down to the ground water, and it moves over land when the soil itself is washed away [@atsdrddt2022]. Then it travels as a passenger, on a grain.

For benzene, with $K_\mathrm{oc}$ near 70, the same sum gives a factor of 7. It gets down to the ground water, and this is why a leaking tank of petrol is a matter for the well. Chapter 12 works with this factor.

*How sure is such a number?* For hexachlorobenzene the profile prints three values of $\log K_\mathrm{oc}$ from three studies: 6.08, 5.22 and 3.59 [@atsdrhexachlorobenzene2015]. The largest is 300 times the smallest. Soils differ, the waiting time differs, and the water of the sample can have fine brown matter in it that nobody saw. When you see one single value in a table, ask how many there were.

## When the molecule has a charge {#sec:mvl-charge}

@eq:mvl-koc has one condition, and it is not small print: *a molecule without a charge*.

::: figure fig:mvl-charge {fig=e2-02-charge-changes-all width=1}
Three molecules come to a plate of clay, which has negative charges. The one with a positive charge is held. The one with a negative charge is turned away and leaves with the water. The third one has no charge, and for it the brown part decides. A drawing.
:::

The plates of most clays have more negative charges than positive ones, for reasons that E7 explains. So a cation finds a place at the clay, and it does not matter to it how brown the soil is. Droge and Goss measured this for many organic molecules with a positive charge. Counted for each place with a negative charge, the clays held them about as strongly as organic matter does. And it changed when other salts were in the water, because the ions of the salt want the same places [@droge2013].

An anion is turned away by the same clay. It swims with the water. Many weed killers are weak acids and are anions in a field, and nitrate from fertiliser is an anion too. You find them in the ground water, though the soil above is full of clay. Molecules with a long chain at one end and a charge at the other do both at once. Chapter 11 has a family of these.

So before you use a table, look at the molecule. Does it have an acid group or an amine? What is its $\mathrm{p}K_\mathrm{a}$, and what is the pH of this soil? If it carries a charge, close the table of $K_\mathrm{oc}$.

::: check chk:mvl-soil
1. Substance P has $K_\mathrm{oc} = 100$ L/kg, and Q has $K_\mathrm{oc} = 100{,}000$ L/kg. Neither has a charge. Which of the two do you look for in the ground water, and which in the dust that the wind takes from a dry field?
2. A gardener digs compost into a poor sand, and its organic carbon goes from 0.5 to 2 percent. What happens to $K_\mathrm{d}$ of P?
3. A third substance is an acid that has lost its proton in this soil. Someone computes $K_\mathrm{d}$ for it with $\log K_\mathrm{oc}$ from a table. What do you say to this number?
:::
