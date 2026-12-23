---
title: Up the Ladder
---

A bottle of wine stands open on a warm shelf for some weeks. Then it is no longer wine. Bacteria from the air have turned its ethanol into ethanoic acid, and people have called the result vinegar for thousands of years. These bacteria need air, and they do not burn the ethanol to the end [@glodo2026]. They go up two steps and stop (@fig:oxy-vinegar).

::: figure fig:oxy-vinegar {fig=o1-13-vinegar-from-wine width=1}
From wine to vinegar. The carbon atom that had the OH has gone up two steps, and the other one is as before.
:::

What is a step? In this section you find out by counting.

## Counting on carbon {#sec:oxy-count}

Oxidation numbers give each shared pair to the richer atom (@def:ele-oxidation-number). For carbon in an organic molecule this gives a short recipe. Each bond to hydrogen counts −1, each bond to another carbon atom counts 0, and each bond to oxygen counts +1. A double bond to oxygen counts twice.

::: derivation der:oxy-electrons-of-a-step (Two electrons for each step) {lean="none: a count with the rules of oxidation numbers"}
Take the carbon atom with the oxygen in three molecules.

- In ethanol, $\ce{CH3CH2OH}$, it has two bonds to hydrogen and one to oxygen: $-2 + 1 = -1$.
- In ethanal, $\ce{CH3CHO}$, it has one bond to hydrogen and two to oxygen: $-1 + 2 = +1$.
- In ethanoic acid, $\ce{CH3COOH}$, it has no hydrogen and three bonds to oxygen: $+3$.

From one molecule to the next the number goes up by 2. A number that goes up by 2 means that two electrons have left. The first step takes away two hydrogen atoms, that is, two protons and two electrons:
$$ \ce{CH3CH2OH -> CH3CHO + 2H+ + 2e-} $$ {#eq:oxy-first-step}
The second step takes in water and gives off the same:
$$ \ce{CH3CHO + H2O -> CH3COOH + 2H+ + 2e-} $$ {#eq:oxy-second-step}
**Try to break it.** Is it always the number 2? A bond C−H (−1) is traded for a bond C−O (+1), and this is always a change of 2. Only a change of a bond between two *carbon* atoms could give another number.
:::

The electrons do not go off into the liquid. Somebody has to take them: this is the oxidant. It takes two for each rung. @fig:oxy-count shows the three rungs with their numbers.

::: figure fig:oxy-count {fig=o1-13-count-the-electrons width=1}
The carbon atom on three rungs. Each bond gets its number, and the sum stands below.
:::

::: example ex:oxy-two-electrons (How much oxygen does a glass of wine need?)
*A glass of wine holds 9.5 g of ethanol (46.07 g/mol). How much oxygen gas is needed to turn it all into ethanoic acid? One mole of gas fills 24 L. How much air is that, if a fifth part of it (0.21) is oxygen?*

*Solution.* The ethanol is $\qty{9.5}{g}/(\qty{46.07}{g/mol}) = \qty{0.206}{mol}$. Two rungs cost four electrons for each molecule. A molecule of $\ce{O2}$ takes up four electrons and becomes two molecules of water. So one $\ce{O2}$ pays for one molecule of ethanol:
$$ \ce{CH3CH2OH + O2 -> CH3COOH + H2O} $$
It takes \qty{0.206}{mol} of oxygen, or $\qty{0.206}{mol} \times \qty{24}{L/mol} = \qty{4.94}{L}$. This is in $\qty{4.94}{L}/0.21 = \qty{23.5}{L}$ of air.

*Check.* The equation has the same atoms on both sides: two C, six H and three O. And the result explains the cork. A closed bottle does not have that much air in it.
:::

## Where do the hydrogens go? {#sec:oxy-hydrogens}

Now look at the arrows of the first step. One hydrogen atom leaves from oxygen, and one leaves from carbon. Each of them leaves its pair behind or takes it along, and you have to know which.

Every oxidant of this section uses the same plan. First the hydrogen atom of OH goes away as a proton. Then the oxygen atom holds on to the oxidant, and the oxidant has an atom that can take a pair. Now a base takes the proton from the *carbon* atom. The pair of the bond C−H has no hydrogen any more. It moves in between carbon and oxygen and becomes the second bond of C=O. And the pair between oxygen and the oxidant goes to the oxidant. @fig:oxy-hydrogens has the arrows.

::: figure fig:oxy-hydrogens {fig=o1-13-where-the-hydrogens-go width=1}
The step in which the double bond forms. The pair of C−H moves in, and the pair between oxygen and the metal goes out. The metal atom ends with two electrons more.
:::

So an alcohol can go up only if the carbon atom with the OH *also has a hydrogen atom*. This decides where each alcohol stops, and @fig:oxy-ladder shows it for three of them.

::: model mod:oxy-ladder (The ladder) {lean="none: a rule that sums up many reactions"}
Each step up takes two electrons and replaces one bond C−H of the carbon atom with the oxygen by a bond C−O.

- **Primary alcohol:** two hydrogen atoms on this carbon atom, so two steps: aldehyde, then acid.
- **Secondary alcohol:** one hydrogen atom, so one step: ketone. Here it stops.
- **Tertiary alcohol:** no hydrogen atom and no step.

*Where to be careful:* a strong oxidant in heat can also break bonds between carbon atoms, and then the ladder has more ends. Fire goes all the way to $\ce{CO2}$.
:::

::: figure fig:oxy-ladder {fig=o1-13-ladder-of-oxidation width=1}
Three alcohols and their ladders. The hydrogen atoms that can be traded are marked.
:::

An aldehyde is a rung on which many reactions do not stop. Why not? With water around, an aldehyde takes up a molecule of water. Then its carbon atom has an OH *and* a hydrogen atom again, like an alcohol, and it goes up once more. So chemists who want the aldehyde keep the water out. They use a mild oxidant in a dry solvent, for example the periodinane of Dess and Martin from 1983 [@libretextsalcoholoxidation2026]. With water and a strong oxidant they get the acid. In @fig:oxy-slider you choose an alcohol and climb.

::: figure fig:oxy-slider {fig=o1-13-oxidation-slider width=1 interactive=oxidation-slider}
Climb the ladder with four alcohols. Methanol has three hydrogen atoms on its carbon atom, and so one rung more than ethanol. The counter shows the electrons that have gone to the oxidant.
:::

::: misconception mis:oxy-needs-oxygen (Oxidation needs oxygen)
*"No oxygen gas came in, so this was not an oxidation."* The word comes from oxygen, and the idea comes from the word. We have found no study that counts it for alcohols. Go back to the count (@sec:oxy-count) and look at @eq:oxy-first-step: ethanal has *no more* oxygen than ethanol. It has two hydrogen atoms less. What makes it an oxidation is that the number on carbon goes up, and the electrons go to a partner. That partner can be oxygen gas, a metal in a high oxidation state, or a large molecule in your liver.
:::

## A colour on the roadside {#sec:oxy-breath}

For most of the last century the usual oxidant for alcohols was a salt of chromium with the oxidation number +6. It is orange. When it takes electrons it goes to +3, and this ion is green. Robert Borkenstein built an instrument from this colour, the Breathalyzer (on the left in @fig:oxy-breath). A driver blew through a tube, the breath went into an acid solution of the orange salt, and a lamp and a light meter saw how much orange was gone [@paprocki2022].

::: figure fig:oxy-breath {fig=o1-13-breath-colour width=1}
A breath test then and now. The old instrument counted electrons by a colour. A fuel cell counts them as an electric current.
:::

The instruments of today do it in other ways. Some look for the bonds of ethanol with infrared light. The small ones that a police officer carries have a fuel cell. There the ethanol gives its electrons to a wire, and the current tells how many. It is @eq:oxy-first-step in a box, and the oxidant is the oxygen of the air.

And the orange salt? It has left most laboratories, because chromium with the number +6 causes cancer in people who breathe its dust or mist at work [@spinazze2026]. The chemistry was good. But a good oxidant for alcohols takes electrons from other molecules as well, and some of those are in us.

## The same two rungs in you {#sec:oxy-liver}

Your liver climbs the same ladder. An enzyme holds the ethanol, takes the proton from its OH, and moves the hydrogen atom of the carbon atom *with its pair* to a carrier, a large molecule called $\ce{NAD+}$ [@plapp2024]. A hydrogen atom with a pair is a hydride, $\ce{H-}$: one proton and two electrons. So the carrier takes exactly the two electrons of one rung (@fig:oxy-liver). A second enzyme does the next rung, from ethanal to ethanoic acid.

::: figure fig:oxy-liver {fig=o1-13-liver-does-it-too width=1}
Two rungs in the body. Each time a carrier takes two electrons. The middle rung is the poisonous one.
:::

The second enzyme matters, because ethanal is a poison. About 8 % of all people, and between 30 and 50 % of the people in East Asia, have a form of this enzyme that works badly [@zhang2026aldh]. In them ethanal piles up between the two rungs after a drink. The face turns red, and that is a sign to drink less or nothing [@ding2018]. Here is a case where it is dangerous to stop in the middle of a ladder.

With two other alcohols the harm is done on the rungs above the start, and both stand in many homes. Methanol is in some fuels for stoves and in some water for car windows. The coolant of a car is mostly ethane-1,2-diol and water. In the body the same enzyme starts the climb. Methanol ends as methanoic acid, which harms the nerve of the eye. The diol ends in part as ethanedioic acid, and its salt with calcium forms crystals in the kidneys [@pubchem2026].

Even a small swallow is dangerous. Methanol can blind, and both can kill. In the first hours the person can feel well, because the climb takes time. So whoever has drunk some, or has perhaps drunk some, calls the emergency number or the poison centre at once and does not wait for signs.

::: check chk:oxy-where-it-stops
@fig:oxy-check-stops has four alcohols and a strong oxidant in water. Where does each of them stop? How many electrons has each molecule given away by then?
:::

::: figure fig:oxy-check-stops {fig=o1-13-check-where-it-stops width=1}
Four alcohols. Count the hydrogen atoms on the carbon atom with the OH.
:::
