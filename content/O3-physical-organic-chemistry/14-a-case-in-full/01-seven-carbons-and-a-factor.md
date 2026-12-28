---
title: Seven Carbons and a Factor
---

This is a case about a thing that nobody can hold in his hand. The ion exists in the middle of a reaction for a tiny part of a second, or it sits in a tube so cold that you would not touch it. What we know of it comes from a clock, a spectrum, a crystal and a computer.

::: figure fig:nor-three-views {fig=o3-14-three-views-norbornyl width=1}
Three views of the ion: a sample in the cold, seven carbon atoms with one plus sign, and a signal in a spectrum. The drawing in the middle shows only the frame, for the question of its bonds is still open.
:::

## A ring with a bridge {#sec:nor-cage}

Take a ring of six carbon atoms and fold it like a boat. Now lay one more carbon atom over it, from the front to the back, as a handle. You have norbornane, or bicyclo[2.2.1]heptane (@def:rin-bicyclo).

::: figure fig:nor-seven {fig=o3-14-seven-carbons-turn width=1 interactive=seven-carbons-turn}
Norbornane with the numbers of its carbon atoms, seen from two sides. C1 and C4 are the heads, C7 is the handle. The places come from a computation for this book. In the reader you turn the molecule.
:::

Learn the seven numbers now, for you will need them on every page (@fig:nor-seven). C1 and C4 are the two *heads*, each with three carbon neighbours. C2 and C3 make one wing, C5 and C6 the other. C7 is the handle on top.

In a boat like this the angles are too small. Carbon with four single bonds likes 109°, and the angle at C7 is only 94°. The cage pays for it.

::: example ex:nor-strain (What waits in the cage?)
In Chapter 2 the measured heats gave norbornane a strain of 69.5 kJ/mol, against groups that are free of strain. A ring of five by itself has 27 kJ/mol. Norbornane has two rings of five that share three carbon atoms.

*Is the cage more than the sum of its rings?* Two rings of five would cost $2 \times 27 = 54$ kJ/mol. The cage costs 15 kJ/mol more, because the shared part cannot bend as two free rings could.

*Can a reaction use it?* Only the part that is gone at the pass counts (@law:str-strain-and-rate). A cation in the cage does not open a ring. So 69.5 is what *waits*, and not what is released. Remember this when somebody says "the cage is under tension, and that is why it is fast".
:::

## Outside and inside {#sec:nor-exo}

At C2 there are two places for a guest. One points away from the other wing, on the side of the handle. The other one points down, under the cage, towards the hydrogen atoms of C6. Chemists have two short words from Greek for them. *Exo* means outside, and *endo* means inside.

::: figure fig:nor-exo-endo {fig=o3-14-outside-and-inside width=1}
The same cage twice, with a leaving group X at C2. Left, *exo*: X is on the side of the handle C7. Right, *endo*: X is under the cage, on the side of C6.
:::

The two are neither the same nor mirror images. They are two different substances, like a pair of *cis* and *trans*, and each of them has a mirror image of its own. In @fig:nor-exo-endo look at the bond from C1 to C6. In the *exo* molecule it stands *behind* the group X, on the opposite side. In the *endo* molecule X itself is on this side. If the chapter had only one figure, it would be this one.

## The clock of 1949 {#sec:nor-factor}

Winstein and Trifan took a leaving group of the best kind, a sulfonate [@winstein1949]. In a sulfonate ester the oxygen atom of the alcohol is bonded to a sulfur atom with a ring, and the whole group goes away as a quiet anion (OTs and OBs in the formulas). Such esters are nothing for a kitchen: one of the simplest irritates skin and eyes and is poisonous when it is swallowed [@pubchem2026]. We need no more than the names and the numbers.

In ethanoic acid the group leaves, and a molecule of the solvent takes its place. Pure ethanoic acid burns the skin badly [@pubchem2026]. This is an SN1 reaction, and its slow step is the opening of the bond. The *exo* ester was 350 times as fast as the *endo* ester [@wikipedianorbornyl2026].

::: example ex:nor-factor (350 as an energy)
*From a ratio to a height.* Two rates at one temperature differ by the difference of their two climbs (@law:pas-eyring):
$$ \Delta\Delta G^\ddagger = RT \ln 350 = \qty{8.314}{J/(mol K)} \times \qty{298}{K} \times \qty{5.86}{} = \qty{14.5}{kJ/mol}. $$

*A second measurement.* A later paper gives 280 for the same pair of esters at 25 °C [@brown1974]. That is 14.0 kJ/mol. The two numbers look different, and the two energies are nearly the same. A logarithm forgives a lot.

*How large is it?* Compare it with a bond: 14.5 kJ/mol is about one part in 25 of what a C−C bond is worth. The whole quarrel is about such a small part. That is why nobody could see the answer at a glance.
:::

::: figure fig:nor-factor {fig=o3-14-factor-of-350 width=1}
Two climbs, for *exo* and for *endo*, drawn from one level. The passes lie 14.5 kJ/mol apart. The clock gives this difference and nothing else: it does not say if the lower pass is unusually low or the higher one unusually high.
:::

Read the last sentence under @fig:nor-factor once more. The rest of the case hangs on it.

## One hand in, no hand out {#sec:nor-hand}

There was a second observation. The *exo* ester has a mirror image. Winstein and Trifan began with one hand only. The product was the *exo* ester of ethanoic acid, and it was a mixture of both hands in equal parts [@wikipedianorbornyl2026].

::: figure fig:nor-hand {fig=o3-14-one-hand-in-no-hand-out width=1}
One hand of the *exo* ester goes in. Out come both hands of the *exo* product, half and half. The mark shows the carbon atom that carried the group at the start. In one half of the product the guest sits on its old neighbour.
:::

Look at the mark in @fig:nor-hand. To make the mirror image, the guest must go to C1 and not to C2, and the bond from C6 must move from C1 to C2. So the frame has changed. Such a move of a carbon atom from one place to the next one has a name of its own, the *Wagner-Meerwein shift*.

And there was a third one. Later, when people could find traces with a gas chromatograph, they looked for the *endo* product. It was less than 0.02 percent [@wikipedianorbornyl2026]. The guest comes in from the outside, always.

So the court has three facts from the early years: a factor of 350, a lost hand, and a product from one side only. Before you go to the models, write down what *you* think is going on.

## Before you go on {#sec:nor-check-one}

::: figure fig:nor-check-side {fig=o3-14-check-which-side width=1}
Four cages with a guest Y, for the questions. They are drawn from different sides.
:::

::: check chk:nor-sides
1. Which of the four molecules of @fig:nor-check-side are *exo* and which are *endo*? Look for the handle first.
2. A factor is 100 at 25 °C. How many kJ/mol are that? What does the factor become at 100 °C, if the difference of the climbs stays the same?
3. Less than 0.02 percent of the product is *endo*. By how much must the two passes to the products differ at least?
4. Somebody says: "The *exo* ester is faster, so its cation is more stable." What is wrong with this sentence?
:::
