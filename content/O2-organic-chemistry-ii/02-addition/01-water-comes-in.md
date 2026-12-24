---
title: Water Comes In
---

Let a little ethanal go into water. This is an experiment for the mind only: ethanal catches fire easily, and it may cause cancer [@pubchem2026]. The liquid was clear, and it stays clear. No gas comes out, no solid falls, and the colour does not change. Did anything happen? With your eyes you cannot tell, so look at @fig:add-three-views, where the particles stand beside the glass.

::: figure fig:add-three-views {fig=o2-02-three-views-hydrate width=1}
Ethanal in water in three views. In the field of the particles only two of many water molecules are drawn. The oxygen atom of the water molecule that came in is drawn darker than the other oxygen atoms.
:::

A water molecule has given a lone pair to the poor carbon atom, and the second line of C=O has become a lone pair of oxygen. This is move A. One proton then changes its place, from the oxygen atom that came in to the one that was there. The product has two OH groups on one carbon atom.

This product is called the *hydrate* of the aldehyde. Take care with the word. On the label of a salt such as copper sulfate, "hydrate" means a solid with water molecules between its ions. Here the water molecule is no longer there as a molecule. Its atoms are bound to carbon. So the hydrate of an aldehyde is a molecule of its own, and it exists in a clear liquid.

## How many of a hundred? {#sec:add-share}

The step goes both ways. A hydrate can lose its water and become an aldehyde again. After some time as many molecules go one way as the other, and then the shares stay as they are. We write the balance like this:

$$ \ce{CH3CHO + H2O <=> CH3CH(OH)2}. $$

Its constant compares the hydrate with the form that has C=O. In a thin solution the amount of water is so large that it does not change. So we leave it out and write

$$ K_\mathrm{h} = \frac{\text{amount of the hydrate}}{\text{amount of the C=O form}}. $$ {#eq:add-hydration-constant}

@fig:add-three-glasses shows what three measured constants mean for a hundred molecules in each glass. Look at it before you read on, and compare it with your prediction.

::: figure fig:add-three-glasses {fig=o2-02-three-glasses width=1}
A hundred molecules of each substance in water at 25 °C. A full dot is a hydrate, and an open ring is a molecule with C=O. Two small numbers do not fit into a hundred dots, and they stand under the glasses.
:::

The glass in the middle is about half and half. In the first glass, you would have to look through 2,000 molecules to find one with C=O. In the third glass you would look through 500 molecules to find one *without* it. The numbers come from a table that compares many measurements, and it chose one value for each substance [@doussin2013].

This answers the question of the museum jar. The group C=O is gone because water has added to it. One thing is different in the jar: there is so much methanal in it that the hydrates join and make short chains such as $\ce{HOCH2OCH2OCH2OH}$ [@rodil2025]. In both, in the thin solution and in the chains, the carbon atom has two single bonds to oxygen and no C=O. When we say 99.95 % in this chapter, we speak of the thin solution.

How do you get from a constant to a share? You need no table for it.

::: law law:add-share {lean="none: a rule of three with measured constants, and the derivation below is all of it"}
**The share.** In a balance between two forms with the constant $K = \text{(changed)}/\text{(unchanged)}$, the share of the changed form is
$$ s = \frac{K}{1 + K}. $$ {#eq:add-share}
:::

::: derivation der:add-share {lean="none: two lines of arithmetic"}
**From the constant to the share.** Take one molecule that is unchanged. The constant says that there are $K$ molecules of the changed form for it. Together these are $1 + K$ molecules, and $K$ of them are changed. So the share is $K/(1 + K)$.

Test it at three places. For $K = 1$ it gives one half, as it must. For a tiny $K$ the 1 below wins, and the share is $K$ itself. For a large $K$ the share comes close to 1, and what is missing is about $1/K$.
:::

::: example ex:add-three-glasses
**Three glasses.** *The constants at 25 °C are 2,000 for methanal, 1.2 for ethanal and 0.0020 for acetone. Which share of each is a hydrate?*

*Solution.* Methanal: $2{,}000/2{,}001 = 0.9995$, which is 99.95 %. Ethanal: $1.2/2.2 = 0.545$, about 55 %. Acetone: $0.0020/1.0020 = 0.0020$, which is 0.20 %.

*Check.* Go back. For ethanal, 54.5 hydrates stand against 45.5 molecules with C=O, and $54.5/45.5 = 1.20$. For methanal, 0.05 % are left, one in 2,000.

*How sure are the numbers?* The table has several measurements for each substance. For ethanal they go from 0.93 to 1.49, so the share lies between 48 and 60 %. For methanal, measured values are 1,278 and 2,270, and the share is 99.9 % with either of them. The first two digits of $K$ may move. The picture of @fig:add-three-glasses does not.
:::

The form of the law is worth a look, because you will meet it again for enols, for rings of sugars and for acids. @fig:add-share-curve draws it over eight powers of ten.

::: figure fig:add-share-curve {fig=o2-02-share-against-k width=1 interactive=share-of-hydrate}
The share against the constant, and the energy on a second line. Each step to the right is a factor of ten. The three compounds stand on one curve.
:::

The curve is flat at both ends and steep in the middle. If a constant is 2,000, you may double it and the share hardly moves. Near $K = 1$ the same factor of two moves the share from 50 % to 67 %. So a chemist who wants to change a share by a small effect needs a substance like ethanal, and not one like methanal.

## What is a methyl group worth? {#sec:add-methyl}

Three constants, 2,000 and 1.2 and 0.0020: in each step a hydrogen atom is replaced by a methyl group. What does this cost? A share cannot tell you, since shares are squeezed together at the ends. An energy can.

::: example ex:add-energy
**The same three as heights.** *How far below or above the C=O form does each hydrate lie at 25 °C?*

*Solution.* With $\Delta G^\circ = -RT\ln K_\mathrm{h}$ and $RT = \qty{2.479}{kJ/mol}$ you get
$$ -\qty{2.479}{} \times \ln \qty{2000}{} = \qty{-18.8}{kJ/mol}, \quad -\qty{2.479}{} \times \ln \qty{1.2}{} = \qty{-0.5}{kJ/mol}, \quad -\qty{2.479}{} \times \ln \qty{0.0020}{} = \qty{+15.4}{kJ/mol}. $$

The first methyl group lifts the hydrate by 18.4 kJ/mol against the C=O form, and the second one by 15.9 kJ/mol.

*Check.* From end to end it is 34.2 kJ/mol. A factor of ten is worth 5.71 kJ/mol, so this is $34.2/5.71 = 6.0$ powers of ten. And $2{,}000/0.0020$ is one million.
:::

::: figure fig:add-two-methyls {fig=o2-02-two-methyls-one-million width=1}
The three hydrates as heights over one common line for the C=O forms. The two steps have almost the same size.
:::

Two methyl groups are worth a factor of a million. That is a large effect for such small groups, and it needs a reason. @fig:add-why-methyl has two. They act at different ends of the step.

::: figure fig:add-why-methyl {fig=o2-02-why-the-methyl-counts width=1}
Two reasons for the effect of a methyl group. Left: before the step the group helps the poor carbon atom. Right: after the step it stands in a narrower place.
:::

The first reason is the *push*. The carbon atom of C=O is poor in electrons. A methyl group gives a little of its charge to such a neighbour, more than a hydrogen atom does. This lowers the energy of the form with C=O. When water has come in, the carbon atom is not as poor any more, and the help is worth less. So a methyl group makes the start better, and there is less to win.

The second reason is the *crowd*. Before the step, three groups stand around the carbon atom in a flat triangle with angles near 120°. After it, four groups stand there with angles near 109°. The groups come closer to each other, and for a methyl group this costs more than for a hydrogen atom. So a methyl group makes the end worse.

Both reasons point the same way, and therefore the three numbers cannot tell you how much of each there is. Hold on to this doubt. In the data lab of this chapter you will look for molecules in which the two reasons pull in different directions.

## A neighbour that pulls {#sec:add-pull}

If a group that pushes makes the constant smaller, a group that pulls should make it larger. Pyruvic acid is a test. It is acetone with one methyl group exchanged for the group COOH. This group is larger than methyl, so the crowd says: fewer hydrates. But its carbon atom is poor in electrons itself, and it stands next to the poor carbon atom of C=O. The pull says: more hydrates. Which reason is stronger here?

::: figure fig:add-acids-with-water {fig=o2-02-acids-with-water-on width=1}
Pyruvic acid and its ion, each with its hydrate and its share in water at 25 °C.
:::

The first line of @fig:add-acids-with-water gives the answer. The constant is 1.4, and that is 700 times the constant of acetone. The pull wins. The second line is just as useful. In the ion, the group beside C=O has a whole negative charge. Such a group does not pull much, and the constant falls again.

::: example ex:add-pyruvic
**From a share back to the constant.** *A book says that of a hundred pyruvate ions in water about 5.7 have taken up water, and of a hundred molecules of pyruvic acid about 58. What are the two constants, and what does the proton of the acid change in energy?*

*Solution.* A constant is changed over unchanged. For the ion it is $5.7/94.3 = 0.060$, and for the acid $58/42 = 1.4$. The ratio is $1.4/0.060 = 23$, and $RT\ln 23 = \qty{7.8}{kJ/mol}$. So the hydrate of the acid lies 7.8 kJ/mol lower against its C=O form than the hydrate of the ion does.

*Check.* A factor of 23 is a little more than one power of ten, so the energy must be a little more than 5.7 kJ/mol.

*What it means.* In a living cell pyruvic acid is there as its ion, because the water in a cell has a pH near 7. There about one ion in eighteen has water on it. In a strong acid it is more than every second one. The same substance answers in a different way when the pH changes.
:::

You can now read a constant in three languages: as a ratio, as a share and as a height. The table has the numbers so far. The constants are for water at 25 °C, and they are from the same source as before [@doussin2013].

| Substance | $K_\mathrm{h}$ | Share of hydrate | $\Delta G^\circ$, kJ/mol |
| --------- | ------ | ------ | ------ |
| methanal | 2,000 | 99.95 % | −18.8 |
| pyruvic acid | 1.4 | 58 % | −0.8 |
| ethanal | 1.2 | 55 % | −0.5 |
| pyruvate ion | 0.06 | 5.7 % | +7.0 |
| acetone | 0.0020 | 0.20 % | +15.4 |

::: misconception mis:add-nothing-happened
"Nothing can be seen, so nothing happened." We found no study that asks students about hydrates. But the thought is a natural one, since most reactions that people remember have a colour, a gas or a solid. Look at the glass of ethanal again. More than half of the molecules have changed, and the liquid looks as before. And look at acetone. There the change does happen, all the time, and only 0.20 % of the molecules are changed at any moment. "It does not happen" and "little of it is there" are two different sentences. @sec:add-heavy-oxygen has the proof.
:::

::: check chk:add-share
1. @fig:add-check-glass has three glasses and three molecules. Which molecule belongs to which glass?
2. A hydrate has a share of 90 %. What is its constant?
3. The constant of an aldehyde is 0.50. How high does the hydrate lie, and which form is the larger part?
4. Your friend says: "Methanal in water is a mixture of a gas and a liquid." What is it in fact?
5. Why is it not enough to say "a methyl group is large" for the difference between methanal and ethanal?
:::

::: figure fig:add-check-glass {fig=o2-02-check-which-glass width=1}
Three glasses with twenty molecules each, and three molecules. A full dot is a hydrate.
:::
