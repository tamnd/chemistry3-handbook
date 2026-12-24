---
title: Why lithium is first
---

Lithium holds its electron most tightly of the five. So it should be the worst giver. In water it is the best one, as @fig:alm-order shows.

::: figure fig:alm-order {fig=i1-05-order-that-surprises width=0.95}
Left, the price of the first electron falls all the way down. Right, the standard potential turns round at sodium and comes back. Data: [@kramida2024; @wagman1982].
:::

## An order with a turn {#sec:alm-order-numbers}

The potentials are −3.040 V for lithium, −2.714 for sodium, −2.936 for potassium, −2.943 for rubidium and −3.027 for caesium. The more negative the number, the more willingly the metal goes into water as an ion (@def:ele-standard-potential). Sodium is the weakest giver, and both ends of the family are the strongest. Two forces must be at work, and they pull in opposite directions.

## Three steps and three payers {#sec:alm-three-steps}

The ionization energy speaks of a single atom in empty space. The potential speaks of a piece of metal and of water. Between them lie two more steps. In Volume I1 we ask at each step who pays (@sec:cyc-who-pays).

1. *Metal to atoms.* $\ce{M(s) -> M(g)}$. The metal is taken apart. This costs energy.
2. *Atom to ion.* $\ce{M(g) -> M+(g) + e-}$. The electron is torn off. This costs much more.
3. *Into the water.* The ion goes into water, and the electron goes to a hydrogen ion: $\ce{M+(g) + e- + H+(aq) -> M+(aq) + 1/2 H2(g)}$. This pays for everything.

The third step has two parts in one, and there is a reason. Nobody can measure the heat for one kind of ion by itself, because water with only positive ions in it does not exist (@ex:sti-ion-in-water). But the half with the hydrogen is the same for all five metals. So all *differences* in the third step come from the metal ion and its water.

::: figure fig:alm-three-steps {fig=i1-05-three-steps-to-an-ion width=1}
Five metals on their way into water, in kJ/mol. Two steps go up and one goes down. The last step is the longest for the smallest ion.
:::

::: example ex:alm-potential-of-lithium (The first against the last)
Compare lithium and caesium step by step, in kJ/mol of enthalpy [@wagman1982].

| Step | Li | Cs | Li minus Cs |
| --- | --: | --: | --: |
| Metal to atoms | 159.4 | 76.1 | +83.3 |
| Atom to ion | 526.4 | 381.9 | +144.5 |
| Into the water | −964.3 | −716.2 | −248.0 |
| Sum | −278.5 | −258.3 | −20.2 |

Lithium pays 228 more in the first two steps, and it wins back 248 in the third. So it ends 20 kJ/mol lower. (The second step is a little more than the ionization energy of the last section, because the gas of electrons is counted at 25 °C. That adds 6.2 kJ/mol to each metal. Differences are taken before rounding.)
:::

@fig:alm-three-steps has all five. The lithium ion is the smallest, with a radius of 68 pm against 177 pm for caesium. A small ball with one charge pulls the negative ends of the water molecules close. It is the same reason that made the lattice of lithium fluoride so strong (@sec:cyc-sizes), and here it works in water (@sec:cyc-into-water).

So the first question of the family has its answer. From lithium to sodium the loss in the water is larger than the saving on the atom, and the metal gets less willing. From sodium to caesium the saving wins on the whole. Between potassium and rubidium the two sides are nearly equal.

## What the entropy takes back {#sec:alm-entropy}

Lithium has a lead of 20 kJ/mol in enthalpy. The potentials say something else: 3.040 against 3.027 V is only 13 mV, and 13 mV times the Faraday constant is 1.3 kJ/mol. Where did the rest go?

A potential measures Gibbs energy, and the entropy counts as well (@eq:ele-gibbs). A lithium ion holds its water in strict order. The molar entropy of the ion in water tells of it: 13 J/(mol K) for lithium and 133 for caesium. The water around a caesium ion is hardly more orderly than elsewhere. (A part of the difference is only the mass of the ion, and the metal has the same part.) When everything is counted, the metals too, this order costs lithium 19 kJ/mol more than caesium at 25 °C. Nearly the whole lead is gone.

The honest sentence is therefore this one. *Water around a small ion lifts lithium from the last place to the first, and the first place is a photo finish.*

## A crowd around a small ion {#sec:alm-crowd}

::: figure fig:alm-waters {fig=i1-05-small-ion-many-waters width=0.95 interactive=small-ion-many-waters}
A lithium ion with four water molecules and a caesium ion with a looser crowd, drawn to one scale. The oxygen atoms point inwards. On the site you turn both.
:::

@fig:alm-waters shows the two crowds. Four water molecules sit tightly around lithium. Around the larger ions there is room for six or more, and they sit further out and change places more often [@wikipediaalkalimetal2026].

You can see the crowd at work without seeing it. Let the ions wander through water, and time them. The smallest ball should be the fastest. The measurement says the opposite.

::: figure fig:alm-drags {fig=i1-05-small-ion-drags width=0.95}
How fast the ions spread in water at 30 °C, and how large a ball in water would have to be to move like that. The bare ions are drawn inside. Data: [@hayamizu2021].
:::

| Ion | Radius in a crystal (pm) | Spreads with (10⁻⁹ m²/s) | Moves like a ball of (pm) |
| --- | --: | --: | --: |
| $\ce{Li+}$ | 68 | 1.0 | 337 |
| $\ce{Na+}$ | 99 | 1.35 | 244 |
| $\ce{Rb+}$ | 149 | 1.7 | 190 |
| $\ce{Cs+}$ | 177 | 1.9 | 170 |

(The radii here are those of Chapter 2. @sec:alm-fit has another table, and its caesium is a little smaller.) The caesium ion moves about like a bare ball of its own size. The lithium ion moves like a ball five times as wide as itself. It has company. It drags its water along (@fig:alm-drags). The same tight hold that makes lithium the best giver makes its ion the slowest walker.

## How deep and how fast {#sec:alm-deep-and-fast}

::: example ex:alm-with-water (Heat with water)
For $\ce{M(s) + H2O(l) -> M+(aq) + OH-(aq) + 1/2 H2(g)}$ the enthalpies of formation give the heat for one mole of metal. Take lithium, in kJ/mol [@wagman1982]:
<!-- chb:allow N007 the enthalpies are printed in this block, from the table that it cites; the volume names no table of its own -->
$$ \Delta H^\circ = \underbrace{\qty{-278.49}{}}_{\ce{Li+}} + \underbrace{(\qty{-229.99}{})}_{\ce{OH-}} - \underbrace{(\qty{-285.83}{})}_{\ce{H2O}} = \qty{-222.7}{kJ/mol}. $$
Sodium has −184.3, potassium −196.5, rubidium −195.3 and caesium −202.4. Lithium gives the most.
:::

Now compare with what people see. In Volume S13 lithium fizzed calmly, sodium melted to a ball, potassium caught fire, and the last two were violent (@sec:fam-on-water). @fig:alm-heat-haste puts both orders into one picture.

::: figure fig:alm-heat-haste {fig=i1-05-heat-against-haste width=1}
Two questions for five metals. The bars give the heat of one mole. The words tell how the metal behaves on water. The calmest one has the longest bar.
:::

::: misconception mis:alm-more-active (The more active metal gives more heat)
*"Caesium reacts most violently, so its reaction gives the most energy."*

Violence is a matter of time (@sec:alm-deep-and-fast). Caesium gives 202 kJ for a mole and lithium 223 (@ex:alm-with-water). For a gram the gap is wide: 32 kJ for lithium and 1.5 for caesium, because a mole of caesium weighs 19 times as much. @fig:alm-more-active has the wrong graph beside the right one. We know of no study that counted how many students think so. The numbers settle it in any case.
:::

::: figure fig:alm-more-active {fig=i1-05-misconception-more-active-more-heat width=0.95}
Left, what many people would draw. Right, the heat of one mole of each metal with water.
:::

Why is caesium so much faster? A table of energies cannot say it. One reason that fits is the melting point. Sodium, potassium, rubidium and caesium melt on the water, and a liquid keeps its surface fresh. Lithium melts only at 180.5 °C and stays solid. A second one is the way up. The first two steps of @ex:alm-potential-of-lithium cost 686 kJ for lithium and 458 for caesium. In a real reaction the steps are not separate, and still the electron leaves caesium more easily.

## Spikes in less than a thousandth of a second {#sec:alm-spikes}

For a long time the violence itself had a simple story. The metal makes hydrogen, the heat lights it, and it goes off. But there is a hole in it. Hydrogen and steam push the water away from the metal, like a cushion. So the reaction should choke itself.

In 2015 a group in Prague looked at a falling drop of metal with a fast camera. Within 0.4 thousandths of a second the smooth drop grew spikes, too early for burning hydrogen. Their computer model gave a reason. Within some millionths of a millionth of a second each atom at the surface loses its electron to the water. What stays behind is a skin of positive ions that repel each other, and the drop flies apart. Every spike is fresh surface [@ballnature2015]. In some pictures the water around the spikes was dark blue for a moment. Remember this colour.

::: figure fig:alm-spikes {fig=i1-05-fast-spikes-of-metal width=1}
What the camera and the model saw. The electrons go into the water, the ions stay and repel each other, and the smooth drop becomes a hedgehog. A drawing after the report [@ballnature2015].
:::

::: pitfall pit:alm-metal-fire (Why it lies under oil)
This belongs to a trained team behind glass, and nobody repeats it. Alkali metals react with the water in the air and in the skin. So they lie under oil or are sealed in glass, and you leave them there. Water does not put out a fire of such a metal. It feeds it, because it makes hydrogen and heat: this is the equation of @ex:alm-with-water. If you ever see such a fire or a broken ampoule, go away, warn others, and call the emergency number.
:::

::: figure fig:alm-deep-or-fast {fig=i1-05-check-deep-or-fast width=0.95}
For the check: six sentences about metals and water.
:::

::: check chk:why-lithium-is-first
1. Which sentences in @fig:alm-deep-or-fast speak of *how deep* and which of *how fast*?
2. In which of the three steps is sodium worse off than lithium? By how much? (Lithium: 159.4, 526.4, −964.3. Sodium: 107.3, 502.0, −849.5.)
3. The crystal radius of the lithium ion is less than half that of the caesium ion. Why is it the slower one in water?
4. Suppose that there were no water, and the five ions went into a liquid that hardly cares about charge. Which metal would be the best giver then?
:::

We followed the ion into the water. The electron we gave to hydrogen, because that is where it ends. But what if the liquid has no use for it?
