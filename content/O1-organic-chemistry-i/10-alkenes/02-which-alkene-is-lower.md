---
title: Which Alkene Is Lower?
---

Three gases have the formula $\ce{C4H8}$ and a straight chain: but-1-ene, (*Z*)-but-2-ene and (*E*)-but-2-ene. Each takes up one molecule of hydrogen, and the product is the same all three times. It is butane. But the heat is not the same. It is 125.0 kJ/mol for the first, 117.9 for the second and 114.8 for the third.

Think about it before you read on. The three walks end at the same place. One of them goes down by 125 and another one by only 115. What does this say about the places where they began?

They began at different heights. The one that gives the most heat stood highest. So heat of hydrogenation is a ruler for the energy of an alkene, and @fig:alk-three-butenes shows how it is held.

::: figure fig:alk-three-butenes {fig=o1-10-one-butane-three-butenes width=1}
Three alkenes and one alkane. All arrows end at butane, so the lengths of the arrows are the heights of the alkenes. The scale begins at 100 and not at zero.
:::

## A ruler from two tables {#sec:alk-ruler}

The *heat of hydrogenation* is the change $\Delta H$ when one mole of an alkene takes up one mole of hydrogen. It has a minus sign, because heat comes out. You could measure it. In 1935 George Kistiakowsky and three co-workers did so for the simplest alkenes [@kistiakowsky1935]. But you can also get it from a table of heats of formation, with a pencil.

::: derivation der:alk-heat-from-table (Heat of hydrogenation from a table) {lean="none: a sum of measured heats"}
Take the law of Hess in the form of @der:hea-formation. The heat of a reaction is the heat of formation of the products minus that of the starting substances. Here there is one product, the alkane:
$$ \Delta H_\mathrm{hyd} = \Delta H_\mathrm{f}(\text{alkane}) - \Delta H_\mathrm{f}(\text{alkene}) - \Delta H_\mathrm{f}(\ce{H2}). $$
Hydrogen gas is an element in its usual form, so its heat of formation is zero, and it drops out:
$$ \Delta H_\mathrm{hyd} = \Delta H_\mathrm{f}(\text{alkane}) - \Delta H_\mathrm{f}(\text{alkene}). $$ {#eq:alk-heat}
**Try to break it.** Two alkenes give the same alkane. Then the first term is the same in both, and the difference of the two heats is the difference of the alkenes and nothing else. If the alkanes are *not* the same, this is no longer true. Keep this in mind, because a trap is waiting there.
:::

::: example ex:alk-heats (Six heats)
*The heats of formation of the gases at 25 °C are given in kJ/mol. The alkanes: ethane −84.0, propane −104.7, butane −125.6 and 2-methylpropane −134.2. The alkenes: ethene +52.4, propene +20.4, but-1-ene −0.6, (Z)-but-2-ene −7.7, (E)-but-2-ene −10.8 and 2-methylpropene −17.9 [@linstrom2026]. Compute six heats of hydrogenation.*

*Solution.* For ethene @eq:alk-heat gives $-84.0 - 52.4 = -136.4$ kJ/mol. For propene it is $-104.7 - 20.4 = -125.1$. The three straight butenes all go to butane. They give $-125.6 + 0.6 = -125.0$, then $-125.6 + 7.7 = -117.9$, and $-125.6 + 10.8 = -114.8$. The branched one goes to 2-methylpropane: $-134.2 + 17.9 = -116.3$ kJ/mol.

*Check.* All six are negative, as they must be when the reaction gives heat. The first one agrees with the 138 kJ/mol that we have put together from three bonds in @ex:alk-worth-it.
:::

@fig:alk-heat-ladder has the six numbers in one picture. Ethene stands apart. After it the steps are small.

::: figure fig:alk-heat-ladder {fig=o1-10-heat-ladder width=1}
The heat that comes out when hydrogen joins, for six alkenes. Computed from heats of formation [@linstrom2026].
:::

## What one more branch is worth {#sec:alk-branches}

Look for a pattern. Count the alkyl groups on the two carbon atoms of the double bond. Ethene has none, propene and but-1-ene have one, the next three have two. Four larger alkenes in @fig:alk-number-of-branches join them and go on to three and four.

::: figure fig:alk-number-of-branches {fig=o1-10-number-of-branches width=1}
Ten alkenes, sorted by the number of alkyl groups on the double bond. Each dot is one alkene, and the bars show the mean of each group. Computed from heats of formation [@linstrom2026].
:::

The dots go down from left to right. The first alkyl group is worth about 10 kJ/mol and the second about 9. The third and the fourth are worth about 5 each. So we have a rule for the pencil: **more alkyl groups on the double bond, lower energy**.

Why does it hold? Chemists give two reasons. In the first one, the pairs of the C−H bonds beside the double bond spread a little into its empty $\pi^*$ orbital, and this lowers the energy. In the second one, a carbon atom of a double bond holds its neighbours better than a carbon atom of a chain does. The more neighbours are carbon atoms and not hydrogen atoms, the more this counts. Both are models, and the ten heats cannot decide between them. The heats are what has been measured.

## Same side, other side {#sec:alk-sides}

(*Z*)- and (*E*)-but-2-ene have the same number of alkyl groups. But they differ by $117.9 - 114.8 = 3.1$ kJ/mol. Here you can see the reason in a model. In the *Z* form the two groups $\ce{CH3}$ are on the same side, and some of their hydrogen atoms come close, as in @fig:alk-e-and-z. In the *E* form they are far apart.

::: figure fig:alk-e-and-z {fig=o1-10-e-and-z-close width=1}
The two but-2-enes to the same scale. The dashed line is the shortest way between a hydrogen atom of one group $\ce{CH3}$ and one of the other. The places of the atoms are calculated.
:::

::: example ex:alk-e-and-z (Three kilojoules as a ratio)
*Suppose that an acid lets the two but-2-enes change into each other. In which ratio do they stand at 25 °C, if only the 3.1 kJ/mol count?*

*Solution.* Between two valleys the ratio is $e^{\Delta/RT}$, with $RT = \qty{2.48}{kJ/mol}$ at this temperature. So
$$ \frac{\text{E form}}{\text{Z form}} = e^{\qty{3.1}{}/\qty{2.48}{}} = e^{\qty{1.25}{}} = \qty{3.5}{}. $$
There are three and a half molecules of the *E* form for one of the *Z* form, or 78 % and 22 %.

*Check.* No difference would give 1 to 1, and 5.7 kJ/mol would give 10 to 1. The number 3.1 lies between them, and so does the ratio.
:::

So a small difference already gives a clear majority, but the *Z* form does not vanish. Remember this when somebody says that a reaction gives "the stable one".

## A trap {#sec:alk-trap}

Now compare (*E*)-but-2-ene with 2-methylpropene. Both have two alkyl groups. The heats are 114.8 and 116.3. So the second one stands higher by 1.5 kJ/mol. Right?

Wrong! Look at the walk down. The first ends at butane, and the second at 2-methylpropane. These are two different valleys, and the second valley lies lower by 8.6 kJ/mol. If you want to compare the two alkenes themselves, take their heats of formation: −10.8 and −17.9. The branched one is *lower*, by 7.1 kJ/mol.

Heat of hydrogenation compares the double bonds. Heat of formation compares the whole molecules. For two alkenes with the same skeleton both give the same answer. For two different skeletons, ask first which question you have.

::: remark rem:alk-errors (How sure are these numbers?)
The heats of formation of the butenes have uncertainties of about 1 kJ/mol each. So 3.1 between *Z* and *E* is safe as a direction but not in its last digit. And the 1.5 kJ/mol between two heats of the last paragraph are less than their uncertainty. In @lab:alk-heats-of-hydrogenation you work this out.
:::

## Hydrogen on oil {#sec:alk-margarine}

What is the ruler good for? Here is a case from the kitchen. The chains of a plant oil have double bonds, nearly all of them *Z*. Each one puts a bend into the chain, and bent chains pack badly, so the oil is liquid. If hydrogen joins the double bonds, the chains become straight and the fat becomes solid. For most of the twentieth century this was how oil was made into margarine and baking fat.

But the factories did not join hydrogen to *all* double bonds. They stopped half way, to get a soft fat. And on the metal a half-finished chain can turn and give its hydrogen back. What comes out then? The answer is in @ex:alk-e-and-z. More of the *E* form comes back than of the *Z* form, because it is lower in energy. @fig:alk-margarine tells the rest.

::: figure fig:alk-margarine {fig=o1-10-margarine-story width=1}
From oil to a hardened fat, and what came with it. The dates are those of the rules in the United States [@fda2024].
:::

Such chains are the *trans* fats of the food labels. They raise the LDL cholesterol in the blood, and that is a danger for the heart. In 2015 the agency for food of the United States decided that oil hardened in part is no longer recognised as safe in food. The last date for the makers was 1 January 2021 [@fda2024]. A difference of a few kilojoules had come to the table of many millions of people.

::: check chk:alk-order-alkenes
Put the five alkenes of @fig:alk-check-order in order, from the least heat of hydrogenation to the most. For which two can you not say which is first without a table?
:::

::: figure fig:alk-check-order {fig=o1-10-check-order-alkenes width=1}
Five alkenes with six carbon atoms. How many alkyl groups does each double bond have?
:::
