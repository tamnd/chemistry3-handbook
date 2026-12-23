---
title: Four laws on one page
---

Coupling is one of the most misused words of chemistry. It sounds as if energy flew from one reaction over to another. Before we close the volume, let us say what coupling is not.

## Six claims {#sec:cou-not-coupled}

| Claim | True? | Why |
| --- | --- | --- |
| A strongly downhill reaction in the same pot drives an uphill one. | no | Without a shared substance there are two reactions, and each goes to its own balance. |
| A wire can couple two reactions in two vessels. | yes | One gives off electrons and the other one takes them, and the wire carries them. |
| ATP splits, and the energy then goes to the sugar. | no | Once the phosphate is free, the payment is lost. The group has to be handed over. |
| If one reaction uses up the product of another, it pulls it. | yes | The product stays rare, so $Q_\mathrm{r}$ of the first one stays below $K$. |
| A catalyst can couple an uphill reaction to nothing at all. | no | It changes the speed in both directions and no $\Delta G$. |
| The heat of one reaction makes another one go, whatever its $\Delta G$. | no | Heat raises the temperature. Then the sign of $\Delta G$ at the new temperature counts. |

The last claim needs a second look, because a furnace seems to be the example for it. The charcoal under a pot of ore does give heat. If the pot is closed, the ore gets hot and splits a little, as far as its line on the map allows, and not more. The same charcoal *in* the pot gives something else: a partner for the oxygen (@fig:cou-fire-is-not-a-pump).

::: figure fig:cou-fire-is-not-a-pump {fig=p3-14-fire-is-not-a-pump width=1}
Two uses of the same coal. Left: only heat crosses the border of the pot, and the ore stays an ore. Right: the coal is inside, and the oxygen has somewhere to go.
:::

So a furnace burns coal for two reasons. One part keeps the place hot, and another part takes the oxygen. Heat can also pay for a chemical step in a roundabout way, through a steam engine and a dynamo. Then electrons are the shared thing, and the engine keeps only the part of the heat that Chapter 4 allows.

## Four laws in one line {#sec:cou-four-laws}

This volume had four laws. Here is one sentence for each.

| Law | In one sentence | What it forbids |
| --- | --- | --- |
| zeroth | Two things that are each in balance of heat with a third one are in balance with each other. | two temperatures for one body at rest |
| first | Energy is not made and not lost; it crosses the border as heat, as work or with matter. | a machine that works on nothing |
| second | The entropy of a thing and its surroundings together never falls. | a cold cup that boils by taking heat from the room |
| third | The entropy of a perfect crystal goes to zero as the temperature goes to 0 K. | reaching 0 K in a finite number of steps |

You can see all four at work in one line on the map of oxides (@fig:cou-four-laws). The axis along the bottom is a temperature, and that such a number exists is the zeroth law. The left end of the line is near $\Delta H^\circ$, the heat of burning the metal. We may add and subtract such heats because of the first law. That the *slope* is $-\Delta S^\circ$, and that a lower line wins, comes from the second. And the value of the slope came out of nothing but heat capacities, in @ex:cou-slopes, and this is the gift of the third law.

::: figure fig:cou-four-laws {fig=p3-14-four-laws width=1}
One line of the map, the line of zinc from 298 to 1000 K, and what each of the four laws gives to it.
:::

We held the temperature and the pressure constant, and the only work was the work of the volume. Then the second law says that the Gibbs energy of what is inside the border never rises. We used it in this form on every page here. For one mixture this makes *one* sign, the sign of the sum of all that can happen together. That is why one reaction can pull another, and also why it cannot do it from outside.

## What the laws do not say {#sec:cou-not-said}

The four laws know no molecules. They would be the same if matter had no atoms, and most of them were found before anybody could count atoms. That makes them safe, and it leaves two questions open.

*How fast?* The map gave carbon a "yes" for copper oxide at room temperature, and nothing happens. The volume on kinetics takes this question.

*Why this number?* We took the entropy of $\ce{CO}$ from a table. Could you compute it from the mass of the molecule and the length of its bond? You can, and the volume on statistical thermodynamics shows how. It finds the same tables from below.

## Which tool when? {#sec:cou-which-tool}

| You ask | Take | Chapter |
| --- | --- | --- |
| Where did the energy go? | a border and an account of heat and work | 2 |
| How much heat does this reaction give? | enthalpies of formation, added with their signs | 3 |
| Can this happen by itself at all? | the entropy of everything together | 4 |
| Where does the entropy in a table come from? | heat capacities, added up from the cold | 5 |
| Can this happen at constant $T$ and $p$? | $\Delta G$ | 6 |
| How does it shift with $T$ or with $p$? | slopes: $-S$ and $V$ | 6, 13 |
| Which way does a substance move? | its $\mu$ on both sides | 7 |
| The gas is at 100 bar. | fugacity in place of pressure | 8 |
| Where does it boil or melt? | two equal $\mu$, and the line of the vapour pressure | 9 |
| The solution is not dilute. | activities | 10, 11 |
| Where does the reaction come to rest? | $Q_\mathrm{r} = K$ and $\Delta G^\circ = -RT\ln K$ | 12 |
| It goes uphill. Is there a way? | a second reaction that shares a substance | 14 |

::: check chk:four-laws
1. A large battery charges the small battery of a phone through a cable. In each of them runs a reaction, and the one in the phone goes uphill. What do the two reactions share? What happens when you pull the plug?
2. Which of the four laws does each of these break? A cup heats itself and cools the room. A lamp shines for ever with no supply. A crystal has $S = \qty{-3}{J/(mol.K)}$ at 10 K in its table.
3. Two reactions in one solution have no substance in common. One has $\Delta G^\circ = \qty{-200}{kJ/mol}$ and the other one $+5$. Does the first one move the balance of the second?
:::
