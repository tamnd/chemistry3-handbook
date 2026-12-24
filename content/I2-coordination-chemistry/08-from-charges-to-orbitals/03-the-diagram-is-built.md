---
title: The Diagram Is Built
---

Now paper and pencil, please. The ladder is better drawn once than looked at ten times.

## Three steps {#sec:mlo-three-steps}

::: figure fig:mlo-three-steps {fig=i2-08-diagram-in-three-steps width=1 interactive=diagram-in-three-steps}
Left the nine clouds of the metal, right the six combinations of the ligands, in the middle what they give together. The heights show the order and are not to scale. In the moving figure the ladder grows step by step.
:::

On the left you write the clouds of the metal: five times d, a little higher one s, and above it three p. On the right you write the six clouds of the ligands, all on one line. This line is *lower* than the d level. The atoms that hold the metal are oxygen, nitrogen, fluorine and the like, and they hold their electrons more firmly than a metal does.

*Step 1. The round ones and the p clouds.* The s cloud meets the group of one, and out come two levels, one low and one high. The three p clouds meet the group of three: three low ones and three high ones.

*Step 2. The d clouds that aim.* $\mathrm{d}_{x^2-y^2}$ and $\mathrm{d}_{z^2}$ meet the group of two. Two levels go down, and two go up. The lower ones are called $\mathrm{e_g}$, and the upper ones get a star, $\mathrm{e_g^*}$, because they have a node against each ligand.

*Step 3. The d clouds that find nobody.* $\mathrm{d}_{xy}$, $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ stay where they were. We carry them over without a change.

Now count, each time. Nine and six went in, that is fifteen. In the middle stand, from below, $1 + 3 + 2$, then 3, then 2, then $1 + 3$. That makes fifteen.

## Fill it {#sec:mlo-fill}

::: figure fig:mlo-floor {fig=i2-08-ligands-fill-the-lower-floor width=1}
First the twelve electrons of the six ligands, then the three of chromium(III). The two high levels at the top are left out.
:::

Each of the six ligands brings a pair. That is twelve electrons, and the six low levels have room for exactly twelve. So the floor is full before the metal has put in a single electron.

::: law law:mlo-electrons-of-the-ligand-fill-below (The electrons of the ligands fill the floor) {lean="none: a counting rule for a drawing"}
In a complex with six ligands that bring one pair each, twelve electrons fill the six low levels. The d electrons of the metal come on top: first to $\mathrm{t_{2g}}$, and then, or with a small gap at once, to $\mathrm{e_g^*}$.
:::

It does not matter which electron came from where. Electrons have no name tags. We say "the electrons of the ligands" because the low levels belong mostly to the ligands, and because the count is easy to do in this way.

::: example ex:mlo-fill-chromium (Chromium(III) with six ammonia)
*The question.* Where do the electrons of $\ce{[Cr(NH3)6]^3+}$ go?

*The ligands.* Six pairs, so 12 electrons. They fill $\mathrm{a_{1g}}$ (2), $\mathrm{t_{1u}}$ (6) and $\mathrm{e_g}$ (4).

*The metal.* Chromium is in group 6 and has the oxidation number 3, so 3 electrons are left.

*Together* there are 15. The last three go to $\mathrm{t_{2g}}$, one into each orbital, with the same spin. The levels $\mathrm{e_g^*}$ stay empty.

*What it says.* Three single electrons, so the salt is drawn towards a magnet. And the smallest step upwards goes from $\mathrm{t_{2g}}$ to $\mathrm{e_g^*}$. It takes $\qty{21500}{cm^-1}$, or 257 kJ/mol [@libretextscrystalfield2022].
:::

Why are the six pairs at home there? Look at their old line on the right and at the new levels. All six levels lie lower than before. This is the bond. The pairs of the ligands have come down, and they pay with a little of their cloud, which goes over to the metal. That is a picture of what the arrow in "ligand → metal" means.

## The same gap, and a new reason {#sec:mlo-same-gap}

::: figure fig:mlo-same-gap {fig=i2-08-same-gap-new-reason width=1}
Left the two shelves of Chapter 4, right the ladder. The five levels in the frame are the same five, with the same electrons.
:::

Hold the frame in @fig:mlo-same-gap against Chapter 4. Three below and two above, with $\Delta_\mathrm{o}$ between them. All that you have learned about filling the shelves stays valid. Only the *reason* has changed, and with it two things that you would not have guessed.

First, the lower shelf is not pushed at all, at least up to now. Its clouds have no partner, so it stands where the d level was. In the old model it went down against the mean. Here it stays, and the upper shelf goes up.

Second, the upper shelf is no longer a cloud of the metal.

::: figure fig:mlo-eg-pushed {fig=i2-08-e-g-is-pushed-up width=1}
The lower and the upper partner for the clover leaf on the axes. Below, plus lies beside plus. Above, a node lies between the metal and each ligand. An electron in the upper orbital is kept out of the space between the atoms.
:::

::: definition def:mlo-ligand-field (Ligand field) {lean="none: a name for a way to see the ligands"}
The **ligand field** is the effect of the ligands on the d orbitals of a metal when one counts both their charges and the overlap of their clouds. In it, $\Delta_\mathrm{o}$ is the distance from $\mathrm{t_{2g}}$ to $\mathrm{e_g^*}$, the d orbitals that have a node against each ligand.
:::

So why does the upper shelf lie high? In Chapter 4 because an electron there is near to negative charges. Now because it has a node against each ligand. The better the overlap, the higher it goes. A ligand can overlap well without any charge, and with this sentence carbon monoxide is allowed to take part in the contest at last.

## Whose electron is it? {#sec:mlo-whose}

::: figure fig:mlo-density {fig=i2-08-density-on-the-ligand width=1}
How much of an orbital belongs to the d clouds of iron, in the ion with iron(II) and six cyanide. Two computations of the same ion, both told in one paper [@engel2013].
:::

An orbital that is made of two clouds belongs in part to each. If the levels had the same height, it would be half and half. The ligands lie lower, so the low level belongs more to them, and the upper one more to the metal. This is the simple expectation (@fig:eig-mixture-shares).

@fig:mlo-density compares it with two real computations. For the lower $\mathrm{e_g}$ both say 33 % iron. So the pair of the ligand is found on the iron for a third of the time. For the upper $\mathrm{e_g^*}$ one says 57 %, which roughly fits the simple expectation (100 less 33, so 67 %), and the other says 35 %. You see, too, that they quarrel about the lower shelf and the empty level. Which of them is right? We cannot tell you. "How much of an orbital belongs to an atom" cannot be measured directly. It depends on where one draws a border in a cloud that has none. What can be measured is the magnet on the chloride ions of @sec:mlo-three-facts. The direction is safe: the electrons are shared, and the numbers for the shares are to be read as rough.

## A ladder from memory {#sec:mlo-error-ladder}

::: figure fig:mlo-error-ladder {fig=i2-08-error-ladder-by-heart width=1}
A ladder that was learned by heart. Fifteen clouds went in, and fourteen levels came out.
:::

If you learn a picture by heart, you forget a line of it, and you do not notice. In @fig:mlo-error-ladder one of the levels of $\mathrm{t_{2g}}$ has been lost. The one who builds the ladder finds it out in five seconds: 9 + 6 is not 14. This is the best thing about building. Waves are never lost. As many go in, as many come out.

::: pitfall pit:mlo-star-and-e-g (One name, two places)
The name $\mathrm{e_g}$ stands on the ladder twice: once below, full of electrons of the ligands, and once above with a star. In Chapter 4 there was only the upper pair, and it was written without a star. When somebody says "the $\mathrm{e_g}$ electrons of nickel(II)", the upper pair is meant.
:::

::: figure fig:mlo-check-cobalt {fig=i2-08-check-fill-cobalt width=1}
Three ladders, each with electrons for cobalt(III) with six ammonia.
:::

::: check chk:mlo-cobalt
Cobalt is in group 9. The gap of $\ce{[Co(NH3)6]^3+}$ is $\qty{22900}{cm^-1}$, and its salts are not drawn towards a magnet.

1. How many electrons belong on the ladder?
2. Which of A, B and C in @fig:mlo-check-cobalt is right? What is wrong with the other two?
3. How many electrons sit in orbitals with a star?
4. Which picture would be right for cobalt(III) with a ligand that makes a small gap?
:::
