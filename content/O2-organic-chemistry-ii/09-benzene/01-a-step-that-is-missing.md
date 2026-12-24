---
title: A Step That Is Missing
---

Here is the same liquid seen by three people. The first looks into a tube, the second thinks of molecules, and the third has a pencil (@fig:bnz-three-views).

::: figure fig:bnz-three-views {fig=o2-09-three-views-benzene width=1}
Benzene and bromine in the dark, in three views. On the left the orange colour stays. In the middle the bromine molecules pass the ring and nothing happens. On the right the usual drawing, which promises three double bonds.
:::

The right field and the left field do not fit. A drawing with three double bonds should take up bromine at once, as each alkene does. The drawing makes a promise, and the liquid does not keep it. How large is the broken promise? For this we need a number, and the best number comes from heat.

## Three heats {#sec:bnz-three-heats}

Hydrogen goes into a double bond when a metal helps (@sec:alk-hydrogen). Two atoms of hydrogen come in, one double bond becomes a single bond, and heat comes out. Take cyclohexene, the ring with one double bond:
$$ \ce{C6H10 + H2 -> C6H12} \qquad \Delta H = \qty{-118.6}{kJ/mol}. $$ {#eq:bnz-first}
The ring with two double bonds, cyclohexa-1,3-diene, takes two molecules of hydrogen, and benzene takes three. All three rings end as the same substance, cyclohexane. This is a gift. The end is the floor of the stairs, and it is the same floor each time. So the heat that comes out tells you how high the start was.

@fig:bnz-stairs shows the three heights. The dashed step at the top is the height that the pattern asks for: three times the first step.

::: figure fig:bnz-stairs {fig=o2-09-stairs-of-hydrogen width=1}
How high three rings stand above cyclohexane, in kJ/mol, from the heats of 1936. The dashed line is the place where a ring with three separate double bonds would stand. The gap between it and benzene is 150.5 kJ/mol.
:::

Read it from left to right. One double bond, 118.6. Two double bonds, 229.6. Three times 118.6 is 355.8, and there the dashed line is drawn. Benzene stands at 205.3, and that is below the ring with two double bonds.

::: example ex:bnz-gap (How large is the gap?)
*How far does benzene lie below a ring with three double bonds that have nothing to do with each other?*

*Before you compute.* Will the answer be larger or smaller than one double bond is worth?

*Step 1, the ruler.* One double bond in a ring of six gives 118.6 kJ/mol. So three of them give
$$ 3 \times \qty{118.6}{kJ/mol} = \qty{355.8}{kJ/mol}. $$

*Step 2, the measured value.* Benzene gives 205.3 kJ/mol.

*Step 3, the gap.* The difference is $355.8 - 205.3 = \qty{150.5}{kJ/mol}$.

*Check with other data.* The table of enthalpies of formation, for the gases at 25 °C, has 82.9 for benzene, −4.32 for cyclohexene and −123.1 for cyclohexane, in kJ/mol [@linstrom2026]. The first step is $-4.32 + 123.1 = 118.8$, and benzene stands $82.9 + 123.1 = 206.0$ above cyclohexane. The gap is $3 \times 118.78 - 206.0 = \qty{150.3}{kJ/mol}$. These numbers come from burning the liquids and not from hydrogen on a metal. Two ways, one answer.
:::

A gap of 150 is large. It is more than the whole heat of one double bond. Now let us say with care what this number is, because it has a trap in it.

::: definition def:bnz-resonance-energy (Resonance energy) {lean="none: a definition, with nothing to prove"}
The **resonance energy** of a molecule is the difference between two energies: the energy of an *imagined* molecule whose double bonds have nothing to do with each other, and the energy of the real one. For benzene, measured with cyclohexene, it is about 150 kJ/mol.
:::

Do you see the trap? The real molecule can be measured. The imagined one cannot, because nobody can put it into a flask. Its energy is computed from a ruler, and somebody has to choose the ruler. So a resonance energy without its ruler is half a number. In this book we say "150 kJ/mol against cyclohexene".

::: derivation der:bnz-missing-energy (Hess with a ruler) {lean="none: Hess's law with measured numbers; the ruler is a choice"}
Let $h_1$ be the heat that one mole of the ruler gives for each double bond. Let $h$ be the heat that the molecule with $n$ double bonds gives. Both end at the same product. Then two ways lead down to this product.

*First way.* The real molecule takes $n$ molecules of hydrogen and gives $h$.

*Second way.* Lift the real molecule up to the imagined one. This costs $E$, the resonance energy. Then let the imagined one go down. It gives $n h_1$, by its definition.

By Hess's law both ways have the same sum (@law:hea-hess): $h = n h_1 - E$. So
$$ E = n h_1 - h. $$ {#eq:bnz-gap}
All the measuring is in $h$. The choice is in $h_1$.
:::

How good are the numbers of 1936? The authors give an error with each of them. @fig:bnz-error-bars shows the heats with their errors, and you may need good eyes to find the bars.

::: figure fig:bnz-error-bars {fig=o2-09-error-bars-on-1936 width=1}
The heats of 1936 with their errors, which are 0.4 to 0.6 kJ/mol. The error of the ruler is multiplied by three on its way to the dashed line. All the errors together make 1.4 kJ/mol, one hundredth of the gap.
:::

The gap is 100 times larger than what can go wrong in the measurement. It is not a mistake of the balance or of the thermometer. By the way, the *corrected* values are a little smaller than those printed in 1936. With the printed ones, 119.6 and 208.4, the gap is 150.4. A fault that is in both numbers falls out of the difference.

Perhaps you think now: two double bonds side by side help each other, and three do so a bit more. Is benzene only the next one in a row? Test it.

::: example ex:bnz-diene-is-not (Is it only being neighbours?)
*How large is the gap of cyclohexa-1,3-diene, whose two double bonds are neighbours?*

*The ruler* is the same, 118.6 for each double bond. Two of them would give 237.2.

*The measured heat* is 229.6. So the gap is $237.2 - 229.6 = \qty{7.6}{kJ/mol}$.

*The comparison.* In the open chain of buta-1,3-diene you found 15.6 kJ/mol (@ex:cjg-fifteen). From two double bonds that are neighbours we get about ten, sometimes a bit more. From three in a closed ring we get 150.

*Check.* If each pair of neighbours were worth 7.6, a ring with three pairs of neighbours would have a gap of 23. Benzene has more than six times as much. Being neighbours is a small effect. The *closed ring of six* is something else.
:::

## One step at a time {#sec:bnz-one-step-at-a-time}

Benzene goes down to cyclohexane by three steps. You know where the stops are, since the ring with two double bonds and the ring with one are the first two tubes. So you can compute each step from the differences. @fig:bnz-ring-by-steps has the picture.

::: figure fig:bnz-ring-by-steps {fig=o2-09-ring-by-steps width=1}
From benzene to cyclohexane, one molecule of hydrogen at a time, from the enthalpies of formation. The first step goes up.
:::

::: example ex:bnz-first-step-up (The first hydrogen)
*How much heat comes out when the first molecule of hydrogen goes into benzene?*

*The numbers.* The enthalpies of formation are 82.9 kJ/mol for benzene and 104.58 kJ/mol for cyclohexa-1,3-diene [@linstrom2026].

*The step.* $\Delta H = 104.58 - 82.9 = \qty{+21.7}{kJ/mol}$.

*What it says.* The sign is plus. No heat comes out, and heat goes *in*. The next step gives 108.9 kJ/mol, and the last one gives 118.8.

*Check.* The sum is $21.7 - 108.9 - 118.8 = \qty{-206.0}{kJ/mol}$, as it must be.
:::

Think about what this means for a chemist with a tap for hydrogen. In an alkene each step runs downhill. In benzene the first step runs uphill, and the reward comes only later. That is why benzene is slow to take hydrogen, although the whole way goes down by 206 kJ/mol. The first molecule of hydrogen does not only open a double bond. It opens the *ring* of electrons, and it has to pay for that.

A sum in this step is hidden, and it is worth finding. A normal double bond would give about 111 to 119 for a step. Benzene asks for 21.7. The difference is 130 to 140 kJ/mol. So nearly the whole resonance energy is lost in the first step. The ring is either closed or it is not.

## Which ruler? {#sec:bnz-which-ruler}

We measured with cyclohexene. Somebody else may say: that is not fair. In the imagined molecule the double bonds are neighbours, so take the diene as the ruler! It has 229.6 for two, so 114.8 for each. A third person takes an open chain with three double bonds in a row, hexa-1,3,5-triene. Its heat was measured too, in 1973 [@linstrom2026].

Try all three in @fig:bnz-ruler.

::: figure fig:bnz-ruler {fig=o2-09-gap-with-another-ruler width=1 interactive=gap-with-another-ruler}
One measured heat, three rulers. The brown bar is benzene and does not change. The outline is the imagined molecule, and it depends on what you compare with. On a screen you choose the ruler and read the gap.
:::

| The ruler | Heat for three double bonds (kJ/mol) | Gap of benzene (kJ/mol) |
|:--|--:|--:|
| cyclohexene, three times | 355.8 | 150.5 |
| cyclohexa-1,3-diene, one and a half times | 344.4 | 139.1 |
| hexa-1,3,5-triene, the (*E*) form, once | 332.3 | 127.0 |

Which one is right? This question has no answer, and that is worth learning once and for all. Each ruler asks another question. The first asks: how much lower is benzene than three double bonds that never met? The third asks: how much lower is it than three double bonds in a row, in an *open* chain? The second and the third have taken a small part of the effect into the ruler already, so less is left for the gap.

All three agree on the main thing. The gap is far above 100 kJ/mol, and in a chain nothing of this size is found.

(The triene was measured as a liquid in a solvent, and the rings as gases. This makes a few kJ/mol of trouble, so read the last line of the table as "about 127".)

::: note {for=teachers}
Learners often ask for *the* resonance energy. Let two groups work with two rulers without telling them so, and let them compare. The quarrel that follows teaches more than the definition.
:::

One warning before we go on. A gap in energy tells you how *low* a molecule sits. It does not tell you how fast it reacts. Benzene does react, with the right partners, and Chapter 10 is full of them. But then it finds a way to keep its ring at the end.

::: check chk:bnz-gap
1. In 1939 the same method was used for rings of *seven* carbon atoms (@fig:bnz-check-gap). Take cycloheptene as the ruler. How large are the gaps of the ring with two double bonds and of the ring with three?
2. The ring of seven with three double bonds is no closed ring of double bonds: one carbon atom has four single bonds. Compare its gap with the one of benzene. What do you conclude?
3. A friend says: "Benzene has 150 kJ of resonance energy in it. We could burn it and get this energy too." What is wrong?
4. Why does it not matter for the gap which metal helped the hydrogen?
:::

::: figure fig:bnz-check-gap {fig=o2-09-check-compute-the-gap width=1}
For questions 1 and 2. Three rings of seven carbon atoms and the heats that they gave with hydrogen, as gases at 82 °C.
:::
