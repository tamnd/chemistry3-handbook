---
title: Crystals in a tangle
---

A chain of polyethylene in a good sample is a thread of some hundred nanometres. Stretch it out in your thoughts, and put the next one beside it, and the next. They would make a perfect crystal. Does this happen?

## Thin plates {#sec:hrd-thin-plates}

It does not. In a melt the chains go through each other like cooked noodles. When crystals start, no chain has the time to pull all of itself out of the tangle. What happens is quicker. A chain lies down with one part, folds back, and lies down again beside itself. Other chains do the same next to it. The result is a thin plate, 10 to 20 nm thick, in which the straight parts stand upright [@wikipediapolymercrystals2026]. It is called a *lamella*.

::: figure fig:hrd-folded-and-tangled {fig=m1-13-folded-and-tangled width=1}
Thin plates with a tangle between them. In the plates the chains are straight and fold back at the surface. Between the plates they are as in the melt. A drawing. The plates of a real sample are 10 to 20 nm thick.
:::

Between the plates lies the rest: folds that are too loose, chain ends, branches, and pieces that belong to two plates at once. They stay in disorder. So a plastic with crystals is never all crystal. There is always a tangle, and only the shares differ.

::: definition def:hrd-semicrystalline (Semicrystalline polymer)
A **semicrystalline polymer** is a solid in which thin crystals of folded chains lie in a tangle of the same chains. The crystals melt at $T_\mathrm{m}$, and the tangle has its own glass transition at $T_\mathrm{g}$. A polymer without crystals is called *amorphous*.
:::

One piece of plastic, one kind of chain, and two behaviours in it. This is why there are two temperatures. The step on the curve belongs to the tangle, and the peak belongs to the plates.

How often does one chain go through a plate? Take a chain with the mass average of the standard polyethylene SRM 1475 from Chapter 3, 53,070 g/mol. It has 1892 units, and each unit is 0.25 nm long in the crystal. The stretched chain is then 476 nm long. A plate of 15 nm has room for one pass of 15 nm, so the chain can cross a plate about 32 times.

::: figure fig:hrd-one-chain-through-two-plates {fig=m1-13-one-chain-through-two-plates width=1}
One chain that belongs to two plates. It passes the first plate three times, goes through the tangle, and passes the second plate twice. Such chains hold the plates together. A drawing.
:::

It does not have to do so in one plate. Some chains go from one plate through the tangle into the next (@fig:hrd-one-chain-through-two-plates). These are the ropes that hold the solid together. Without them the plates would slide off each other like the pages of a book without a spine. A wax has the same plates, but its chains are too short for the way to the next plate. A wax crumbles.

## Who can lie down? {#sec:hrd-who-can-lie-down}

A chain fits into a crystal only if it has the same shape at each place. This gives a rule that needs no measurement.

- *Polyethylene* is a zigzag of carbon atoms with two hydrogens each. Nothing is in the way, and it crystallizes fast.
- *Polypropylene* has a methyl group at each second carbon atom. If all these groups stand on the same side, the chain is regular and crystallizes. This form is called *isotactic*. If they stand to the left and right by chance, the chain is *atactic*. It gives a soft and sticky mass without crystals.
- *Polystyrene* of a yoghurt cup has its rings by chance on both sides, so it has no crystals. It is a glass, and light goes through it.
- *Branches* disturb. A long chain with a side arm at each fiftieth carbon atom has shorter straight parts, and fewer of them.

Chapter 11 has the metal catalysts that put the groups on one side. Here you see what they are good for: they make the difference between a glue and a stiff pipe.

::: figure fig:hrd-chains-in-the-crystal {fig=m1-13-chains-in-the-crystal width=1}
The crystal of polyethylene, seen from the side and along the chains. A unit is 0.25 nm long, and one chain takes 0.185 nm² of the plane. Both numbers are computed from the bond length, the bond angle and the density of the crystal. The way in which the chains are turned is a drawing.
:::

## The share from a density {#sec:hrd-share-from-density}

The chains in the plates lie closer than in the tangle. So the crystal is denser, and the density of the whole piece tells you how much crystal is in it. You need the two pure numbers: the density $\rho_\mathrm{c}$ of a perfect crystal and the density $\rho_\mathrm{a}$ of the pure tangle.

::: law law:hrd-share-of-crystals (Share of crystals from the density)
A piece of plastic has the density $\rho$. Its crystals have the density $\rho_\mathrm{c}$, and its tangle has $\rho_\mathrm{a}$. Then the share of the *mass* that is crystal is
$$ w_\mathrm{c} = \frac{\rho_\mathrm{c}}{\rho} \cdot \frac{\rho - \rho_\mathrm{a}}{\rho_\mathrm{c} - \rho_\mathrm{a}}. $$ {#eq:hrd-share}
It holds when there are only these two parts, no air and no filler.
:::

::: derivation der:hrd-share-of-crystals (Two volumes add) {lean="none: a sum of two volumes solved for one share"}
*The idea.* Masses add, and volumes add too. Densities do not.

*Volumes.* A piece has the mass $m$. Its crystals have the mass $w_\mathrm{c}m$, and the tangle has the rest. The two volumes together are the volume of the piece:
$$ \frac{m}{\rho} = \frac{w_\mathrm{c}m}{\rho_\mathrm{c}} + \frac{(1-w_\mathrm{c})m}{\rho_\mathrm{a}}. $$

*Divide by $m$ and collect the share:*
$$ \frac{1}{\rho_\mathrm{a}} - \frac{1}{\rho} = w_\mathrm{c}\left(\frac{1}{\rho_\mathrm{a}} - \frac{1}{\rho_\mathrm{c}}\right). $$

*Bring each side on one fraction line:*
$$ \frac{\rho - \rho_\mathrm{a}}{\rho\,\rho_\mathrm{a}} = w_\mathrm{c}\,\frac{\rho_\mathrm{c} - \rho_\mathrm{a}}{\rho_\mathrm{c}\,\rho_\mathrm{a}}, $$
and @eq:hrd-share follows when you solve for $w_\mathrm{c}$.
:::

Test the ends. With $\rho = \rho_\mathrm{a}$ the share is 0, and with $\rho = \rho_\mathrm{c}$ it is 1. And what does the fraction $(\rho - \rho_\mathrm{a})/(\rho_\mathrm{c} - \rho_\mathrm{a})$ mean without the factor in front? It is the share of the *volume*. The share of the mass is a little larger, since the crystal is the denser part.

::: example ex:hrd-bottle (The wall of a drink bottle)
The PET of a bottle has a density of about 1.38 g/cm³ [@wikipediapetplastic2026]. The crystal has 1.455 and the glass without crystals 1.335 [@dilorenzo2024]. How much is crystal?

$$ w_\mathrm{c} = \frac{\qty{1.455}{}}{\qty{1.38}{}} \cdot \frac{\qty{1.38}{} - \qty{1.335}{}}{\qty{1.455}{} - \qty{1.335}{}} = \qty{1.054}{} \times \qty{0.375}{} = \qty{0.395}{} $$

About 40 percent of the mass. But look at the difference in the numerator. It is 0.045, and the density has only two decimals. If the true value is 1.375 or 1.385, the answer is 35 or 44 percent. So the honest result is "between a third and nearly a half".
:::

The lesson of this example is general. The method needs a density with three or four decimals, because it lives on a small difference.

::: example ex:hrd-one-sample-two-densities (One polymer, two densities)
The certificate of SRM 1475 gives two densities for the same polyethylene. As it came from the producer it had 0.954 g/cm³. After a treatment with slow cooling, for which the certificate names a standard procedure, it had 0.978. In its equation for the heat capacity the certificate uses 1.000 for the crystal, and 0.855 for the tangle follows from it [@nbs1475]. What are the shares?

$$ \frac{\qty{1.000}{}}{\qty{0.954}{}}\cdot\frac{\qty{0.099}{}}{\qty{0.145}{}} = \qty{0.72}{} \qquad\text{and}\qquad \frac{\qty{1.000}{}}{\qty{0.978}{}}\cdot\frac{\qty{0.123}{}}{\qty{0.145}{}} = \qty{0.87}{} $$

The chains are the same, with the same averages. No bond has changed. Only the time to fold was different, and the sample went from 72 to 87 percent of crystal.
:::

::: figure fig:hrd-share-from-density {fig=m1-13-share-from-density width=1}
The share of crystals against the density for polyethylene, between 0.855 and 1.000 g/cm³. The two circles are SRM 1475 before and after its treatment. The line is computed from @eq:hrd-share, and the two densities are measured [@nbs1475].
:::

So "the density of polyethylene" is not one number. It is a property of the *sample*, as the averages of Chapter 3 are. The sign of recycling code 4 has about 0.92 g/cm³, and code 2 has 0.93 to 0.97. With the same two pure densities, 0.92 means 49 percent of crystal and 0.96 means 75 percent. The first sort has many branches, and the second has few.

::: figure fig:hrd-straight-or-branched {fig=m1-13-straight-or-branched width=1}
The two sorts of polyethylene on the scale of the density, with the share of crystals. Straight chains lie down well, and branched ones do not. The shares are computed.
:::

## Why milky? {#sec:hrd-why-milky}

Hold a clear plastic cup against the light, and then an empty milk bottle of polyethylene without colour. Through the cup you can read a page. The bottle lets light through too, but it is milky, and nobody added a white powder. Why?

Light bends at a border between two parts in which it has two speeds. The crystals are denser than the tangle, so each plate is such a border. The plates are much thinner than a wave of light. But they grow in groups, from one point to all sides, and these round groups are 1 to 100 micrometres large. This is as large as a wave of light or larger, so the light is thrown to all sides, as in a fog.

::: figure fig:hrd-why-milky {fig=m1-13-why-milky width=1}
Light in three plastics. Left: a glass without crystals lets the light through. Middle: round groups of plates throw it to all sides. Right: many small crystals that are smaller than a wave of light leave it clear. A drawing.
:::

The rule has an exception, and a drink bottle is the exception. It has crystals and is clear. Its wall was pulled in two directions while it was above $T_\mathrm{g}$, and the crystals that formed are small. They are smaller than a wave of light, so the light does not notice them. Let the same PET cool slowly, and it turns white.

So "clear" means either *no crystals* or *only small ones*. From a look you cannot decide which.

::: figure fig:hrd-check-share {fig=m1-13-check-share width=0.95}
The volume of one gram for four samples of polypropylene, K, L, M and N. The two ends of the scale are the pure tangle and the pure crystal.
:::

::: check chk:hrd-crystals-in-a-tangle
1. @fig:hrd-check-share uses the volume of one gram and not the density. Why is the scale of the share now even? Read the four shares.
2. One of the four cannot be polypropylene of one kind without anything added. Which one, and what could it be?
3. Polystyrene is a chain with a large ring at each second carbon atom. Why does the yoghurt cup have no melting temperature?
4. A sample of polyethylene contains fine air bubbles. Is the share that you compute from its density too high or too low?
:::
