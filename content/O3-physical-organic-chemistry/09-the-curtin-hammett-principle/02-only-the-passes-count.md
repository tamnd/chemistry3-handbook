---
title: Only the passes count
---

Share times speed is a good rule, but it needs three numbers: one ratio of shares and two rate constants. Now something nice happens. Written as energies, two of them fall together, and one number is left.

## One arrow is left {#sec:cuh-one-arrow}

::: figure fig:cuh-two-hills-one-fast-valley {fig=o3-09-two-hills-one-fast-valley width=1 interactive=two-hills-two-valleys}
Two shapes, a low hill between them, and two high passes to the products. Only the arrow between the two tops decides the ratio. Model. In the moving figure you shift both valleys and both passes, and you read the shares and the products.
:::

::: derivation der:cuh-principle (From shares and speeds to one gap) {lean="none: three exponentials multiplied, all steps on the page"}
*One.* The door is fast, so the shapes are in balance: $[\mathrm{B}] = K\,[\mathrm{A}]$. If B lies higher than A by $\Delta G^\circ$, then $K = \mathrm{e}^{-\Delta G^\circ/(RT)}$.

*Two.* Each product grows by its own exit, and so
$$ \frac{\text{rate of } \mathrm{P_B}}{\text{rate of } \mathrm{P_A}} = \frac{k_\mathrm{B}[\mathrm{B}]}{k_\mathrm{A}[\mathrm{A}]} = K\,\frac{k_\mathrm{B}}{k_\mathrm{A}}. $$ {#eq:cuh-share-times-speed}

*Three.* Nothing on the right side changes with time. If the two rates always have the same ratio, the two amounts have it, too.

*Four.* Each constant has its own climb, from its own valley: $\Delta G^\ddagger_\mathrm{A}$ from A, and $\Delta G^\ddagger_\mathrm{B}$ from B. The Eyring equation gives $k_\mathrm{B}/k_\mathrm{A} = \mathrm{e}^{-(\Delta G^\ddagger_\mathrm{B} - \Delta G^\ddagger_\mathrm{A})/(RT)}$, because $kT/h$ cancels.

*Five.* Multiply by $K$. In the exponent now stands $\Delta G^\circ + \Delta G^\ddagger_\mathrm{B} - \Delta G^\ddagger_\mathrm{A}$. Read it on the drawing. Start in valley A. Go up to valley B, and climb from there to pass B. You stand on top of pass B. Now subtract the climb from A to pass A. What is left is the height of pass B above pass A. The valleys are gone.
:::

::: definition def:cuh-principle (Curtin-Hammett principle) {lean="none: a definition, with nothing to prove"}
Two shapes change into each other fast, and each of them makes its own product, slowly and for good. Then the ratio of the products depends only on the difference in Gibbs energy between the two [[transition-state|transition states]]. This is the [[curtin-hammett-principle|Curtin-Hammett principle]].
:::

::: law law:cuh-principle (Two passes give the ratio) {lean="none: derived in der:cuh-principle, a statement about rates"}
Let the two shapes change into each other much faster than they react, and let no product go back. Let $\Delta\Delta G^\ddagger$ be the Gibbs energy of the pass to P~B~ minus that of the pass to P~A~, both from *one* zero. Then
$$ \frac{[\mathrm{P_B}]}{[\mathrm{P_A}]} = K\,\frac{k_\mathrm{B}}{k_\mathrm{A}} = \mathrm{e}^{-\Delta\Delta G^\ddagger/(RT)}. $$ {#eq:cuh-principle}
:::

It is named after David Curtin and Louis Hammett [@wikipediacurtinhammett2026]. This is the Hammett of Chapter 4 and of Chapter 7, and he has a third idea here.

::: example ex:cuh-ten-to-one (Ten to one)
*Pass B lies 5.7 kJ/mol lower than pass A. What is the ratio of the products at 298.15 K?*

*Solution.* $\Delta\Delta G^\ddagger = -5.7$ kJ/mol, so
$$ \frac{[\mathrm{P_B}]}{[\mathrm{P_A}]} = \mathrm{e}^{\qty{5.7}{}/\qty{2.479}{}} = \qty{10.0}{}. $$

*Look back.* We did not ask for the shares. If you miss them, read the law again. The shares are in $K$, and the speeds are in $k_\mathrm{B}/k_\mathrm{A}$. Together they give 10, whatever each of them is.
:::

::: figure fig:cuh-valley-moves {fig=o3-09-valley-moves-nothing-changes width=1}
Model. Three molecules with the same two passes. Valley B lies 0, 4 and 12 kJ/mol higher than valley A. The shares go from 1 : 1 to 127 : 1, and the ratio of the products is 1 : 10 each time.
:::

@fig:cuh-valley-moves can feel like a trick. In the third drawing B is so rare that a hundred molecules may have none of it. Still ten of eleven products come from B. What has changed to make this possible? The *climb*. The higher valley B lies, the shorter is the way from there to the top, and the larger is $k_\mathrm{B}$. The rare shape is rare and fast *for the same reason*: it stands high.

## Two sentences that seem to fight {#sec:cuh-two-sentences}

"The shares do not matter." "The ratio is the share times the speed." Which one is right? Both, and the difference is what you hold in your hand.

- You know the two *passes*, from one zero. Then you need no shares.
- You know the two *rate constants*, each from its own shape. Then you need the shares as well, because each constant was measured from its own valley.

The mistake is to mix the two. Somebody takes the difference of the two climbs, forgets that they start at different heights, and puts it into @eq:cuh-principle. The general article warns of this, and of the sentence "the shares never matter" [@wikipediacurtinhammett2026].

::: pitfall pit:cuh-two-zeros (Two climbs from two valleys)
$\Delta G^\ddagger_\mathrm{B} - \Delta G^\ddagger_\mathrm{A}$ is not $\Delta\Delta G^\ddagger$ of this chapter, unless the valleys are equally high. Take the opening page. The shapes differ by $2.479 \times \ln 199 = 13.1$ kJ/mol, and the speeds by $2.479 \times \ln 3781 = 20.4$ kJ/mol. The gap between the tops is $20.4 - 13.1 = 7.3$ kJ/mol, and that is 95 to 5. Draw both valleys and both tops before you subtract.
:::

The shares do matter for one more thing: for the *speed* of the whole. A deep valley A makes the climb longer for everybody, also for those who go over B. So a change that lowers only the valley makes the reaction slower and does not touch the ratio. We come back to this in @sec:cuh-trap.

## A ruler for the gap {#sec:cuh-ruler}

::: figure fig:cuh-ratio-against-gap {fig=o3-09-ratio-against-gap width=1}
The ratio of the products against the gap between the passes at 25 °C, on powers of ten. Computed.
:::

| Gap in kJ/mol | 1 | 2 | 4 | 5.7 | 7.3 | 11.4 | 17.1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ratio | 1.5 : 1 | 2.2 : 1 | 5.0 : 1 | 10 : 1 | 95 : 5 | 99 : 1 | 999 : 1 |

Learn one number: *5.7 kJ/mol is a factor of ten at room temperature.* Twice as much is a hundred, and three times as much is a thousand. The hills themselves are 80 or 100 kJ/mol high. So a difference of a few percent between two hills decides what is in the flask.

::: example ex:cuh-error-of-a-kilojoule (What is one kilojoule worth?)
*A computer program finds the two passes 100.0 and 95.7 kJ/mol high. Its difference may be wrong by 1 kJ/mol. What may you say about the ratio?*

*Solution.* The gap is 4.3 kJ/mol, and the ratio is $\mathrm{e}^{4.3/2.479} = 5.7$. An error of 1 kJ/mol is a factor of $\mathrm{e}^{1/2.479} = 1.50$, up or down. So the ratio lies between 3.8 and 8.5.

*Look back.* "The minor product is between 11 and 21 %" is an honest sentence. "Our program foretells 5.7 to 1" is not. One kilojoule is 1 % of the hill, and it moves the result by half of itself.
:::

What about temperature? If the gap stays the same, the ratio grows in the cold, because $RT$ gets smaller (@fig:cuh-ratio-with-temperature). A gap of 5.7 kJ/mol gives 6 to 1 at 100 °C, 10 to 1 at 25 °C and 34 to 1 at −78 °C. This is a reason why chemists cool a reaction that must choose. But the gap need not stay the same. It has a part from entropy, and @exr:cuh-colder shows a case in which cooling makes things worse. And in the cold the door gets slower, too.

::: figure fig:cuh-ratio-with-temperature {fig=o3-09-ratio-with-temperature width=1}
One gap of 5.7 kJ/mol at five temperatures. Computed, with a gap that does not change with temperature.
:::

## An amine with two shapes {#sec:cuh-amine}

Now a real molecule. *N*-methylpiperidine is a ring of six like cyclohexane, with a nitrogen atom in one corner and a methyl group on it. It is a liquid that is highly flammable and burns skin and eyes [@pubchemmethylpiperidine2026]. We need it only on paper. The methyl group can point outward from the ring (equatorial) or upright (axial). The lone pair takes the other place (@fig:cuh-amine-two-shapes).

::: figure fig:cuh-amine-flips {fig=o3-09-amine-flips-and-reacts width=1}
The two shapes and their two products. A partner Z comes to the lone pair. Where Z ends up tells you which shape reacted.
:::

::: figure fig:cuh-amine-two-shapes {fig=o3-09-amine-two-shapes width=1 interactive=amine-two-shapes-turn}
The same two shapes as balls and sticks. Left, the methyl group outward. Right, upright, close to two hydrogen atoms of the ring. In the moving figure you turn them. Built by a program with the angles of a tetrahedron and round lengths.
:::

::: example ex:cuh-methylpiperidine (The common one wins, but not by its share)
*The upright shape lies 3.16 kcal/mol, which is 13.2 kJ/mol, higher than the outward one. In a reaction at the nitrogen the products are 95 to 5, and the larger part comes from the outward shape [@wikipediacurtinhammett2026]. What do these numbers say?*

*Solution.* The shares: $\mathrm{e}^{13.2/2.479}$, about 207 to 1. The products: 95 to 5, or 19 to 1. So the gap between the passes is $2.479 \times \ln 19 = 7.3$ kJ/mol. It is smaller than the gap between the valleys.

The rare shape has a share of 1 in 208, and it makes 1 in 20 of the product. So each molecule in the rare shape leaves $207/19 = 11$ times as fast as one in the common shape.

*Look back.* The common shape does give the main product here. A friend who counts heads gets the right winner. But he foretells 207 to 1, and he is wrong by a factor of eleven. *A right winner is no evidence for a right reason.*
:::

Is the door wide? The nitrogen atom turns inside out like an umbrella in the wind. A table of measured and computed hills has 8.7 kcal/mol for this flip, or 36 kJ/mol [@stylianakis2023]. With the Eyring equation this is about 2.6 million flips per second from the common shape, if we put the measured heat of the flip in the place of its Gibbs energy. A reaction that takes minutes has no chance to disturb this balance.

::: check chk:only-the-passes-count
1. A reaction gives 80 % of P~A~ and 20 % of P~B~ at 25 °C. How large is the gap between the passes, and which pass is higher?
2. In @fig:cuh-check-which-arrow there are four arrows. Which of them do you need for the ratio of the products? Which three together do the same job? Which one tells you the shares?
3. A new solvent makes valley A deeper by 3 kJ/mol and leaves the two passes and valley B where they are. What happens to the ratio, to the shares and to the speed?
4. Two shapes have equal shares. Does the ratio of the products have to be 1 to 1?
:::

::: figure fig:cuh-check-which-arrow {fig=o3-09-check-which-arrow-counts width=1}
For check question 2. Two valleys, two passes, and four arrows, numbered from 1 to 4.
:::
