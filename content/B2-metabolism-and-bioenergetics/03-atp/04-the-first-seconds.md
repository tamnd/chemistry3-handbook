---
title: The First Seconds
---

## Empty in three seconds? {#sec:adp-three-seconds}

You sit, and then you jump up and run up the stairs as fast as you can. In the first moment nothing in your legs has had time to change. The heart still beats as before, and the blood brings what it brought a second ago. But the muscle uses ATP now, and much of it. In the hardest work the use may be more than 100 times that at rest [@calbet2020].

A muscle at rest holds about 8.2 mmol of ATP in each litre of its cell water [@valkovic2017]. Suppose that a hard-working one uses 3 mmol/L in each second. This number is invented, and it has a size that can be reached. Then the ATP is gone in $8.2/3 = 2.7$ seconds. *Do you fall down on the third step?*

You do not. And if you could look into the muscle, you would find something stranger. After five seconds of hard work the ATP is still nearly where it was. A second store fills it up, as fast as it is used.

## A second molecule with a phosphate {#sec:adp-second-store}

::: definition def:adp-phosphocreatine (Phosphocreatine) {lean="none: a definition of a word, with nothing to prove"}
**Phosphocreatine**, also called creatine phosphate, is creatine with a phosphoryl group on one of its nitrogen atoms. In muscle an enzyme, creatine kinase, passes this group to ADP and back:

$$ \text{phosphocreatine} + \text{ADP} + \ce{H+} \rightleftharpoons \text{creatine} + \text{ATP}. $$ {#eq:adp-creatine-kinase}
:::

It is one single step (@fig:adp-store-and-coin). No long path has to wake up, no oxygen is needed, and both partners swim beside each other already. This is why it is so fast. A body of 70 kg has about 120 g of creatine, and in a muscle at rest most of it carries a phosphate [@wikipediaphosphocreatine2026].

::: figure fig:adp-store-and-coin {fig=b2-03-store-and-coin width=1}
The store and the coin. Phosphocreatine gives its phosphate to ADP, and ATP is there again. In quiet times the reaction runs back and fills the store.
:::

Why does phosphocreatine lie so high? Ask the four reasons again. Here the phosphate sits on nitrogen. As long as it sits there, this nitrogen has to share its electrons with phosphorus. When the phosphate goes, creatine has three nitrogen atoms around one carbon atom, and one positive charge is spread over all three. The second reason of @sec:adp-places-to-share does most of the work.

::: example ex:adp-store (How well does the store fill the coin?)
Phosphocreatine with water has −43.1 kJ/mol, and ATP with water has −30.5 [@bettendorff2026]. Compute $\Delta G^{\circ\prime}$ and $K'$ for the transfer to ADP at 25 °C.

*Estimate.* The first falls deeper than the second by about 13 kJ/mol. This is a little more than two powers of ten.

<!-- chb:allow N007 the two energies are given in the example, from the table that it cites; the volume names no table of its own -->
*Solution.* $\Delta G^{\circ\prime} = -43.1 + 30.5 = -12.6$ kJ/mol, and $K' = e^{12.6/2.479} = 161$.

*Check.* There is a second way to this number. People who study muscles use $1.66 \times 10^9$ L/mol for the reaction with its H⁺ written out [@valkovic2017]. At pH 7 this is $1.66 \times 10^9 \times 10^{-7} = 166$. The two values come from different tables and differ by 3 percent. We go on with 166.

*What if* the cell becomes more acid? H⁺ stands on the left of @eq:adp-creatine-kinase, so it pushes to the right. At pH 6.5 the constant is $1.66 \times 10^9 \times 10^{-6.5} = 520$. A little acid helps the store to pay out.
:::

## Ten seconds on paper {#sec:adp-ten-seconds}

Now we can compute the first seconds. In the muscle at rest the review gives 42 mmol/L of creatine in all, and 85 percent of it has a phosphate [@valkovic2017]. So we start with 35.7 mmol/L of phosphocreatine, 6.3 of creatine and 8.2 of ATP. How much ADP is there? If the reaction of creatine kinase is at rest, then

$$ [\text{ADP}] = \frac{[\text{ATP}]\,[\text{creatine}]}{K'\,[\text{phosphocreatine}]} = \frac{\qty{8.2}{} \times \qty{6.3}{}}{166 \times \qty{35.7}{}} = \qty{0.0087}{mmol/L}. $$ {#eq:adp-free-adp}

About 9 µmol/L! For each ADP that swims free there are more than 900 ATP. This is too little to be seen directly, and it is found by this sum. An open collection of numbers on cells has the same 9 µmol/L for a human muscle at rest [@bionumbersatp2026].

The model has three rules. The work takes 3 mmol/L of phosphate groups in each second. Creatine kinase is so fast that its reaction is always at rest. And for ten seconds nothing else makes ATP.

::: figure fig:adp-ten-seconds {fig=b2-03-first-ten-seconds interactive=first-ten-seconds width=1}
Ten seconds of hard work in an invented muscle. The lines are computed with the three rules in the text and are not measured. Phosphocreatine falls, and ATP stays. The dashed line shows ATP without the store.
:::

Read @fig:adp-ten-seconds from left to right:

| Time | Phosphocreatine | ATP | free ADP |
| -----: | -----: | -----: | -----: |
| 0 s | 35.7 mmol/L | 8.20 | 0.009 |
| 5 s | 20.7 mmol/L | 8.16 | 0.05 |
| 10 s | 6.0 mmol/L | 7.9 | 0.29 |

The store has lost five sixths of its phosphate, and ATP has lost 3 percent. *Which substance has changed most, by its factor?* It is ADP. It is 33 times what it was. A small number that grows by a large factor is a good alarm. ATP itself would be a bad one, because it hardly moves until it is too late. In Chapter 13 you will see how a cell reads such alarms.

And at 12 seconds? The store is nearly empty, and now ATP begins to fall, and fast. A real muscle does not get there in this way. The path of Chapter 6 starts within the first seconds, and the muscle gets slower. In a real sprint, too, the store is used up within a few seconds after the start [@calbet2020].

You need not take the picture on trust. Phosphorus atoms give a signal in a strong magnet, and each phosphate has a line of its own. A muscle that works in such a magnet shows the line of phosphocreatine getting smaller and that of free phosphate growing by the same amount, while ATP stays the same [@valkovic2017]. Nobody has to take anything out of the leg.

Two groups found phosphocreatine in 1927, one in Cambridge in England and one at Harvard in the United States. What it does in the cell became clear only in the years after [@wikipediaphosphocreatine2026].

## A buffer {#sec:adp-buffer}

You know this kind of behaviour from another place. A buffer solution keeps its pH nearly constant while you add acid, because a store on both sides of a reaction takes the blow (@def:buf-buffer). Phosphocreatine and creatine do the same for the quotient of ATP and ADP. And like a buffer, the pair is worth something only as long as both partners are there.

A sentence about what is *not* said here. This section speaks of a molecule in a muscle. It says nothing about what anybody should eat or how anybody should train.

::: check chk:adp-store
@fig:adp-check-store shows two model muscles in the same hard work. One has a store of phosphocreatine and the other one has none.

1. Which pair of curves belongs to which muscle?
2. At which second does ATP begin to fall fast in the muscle with the store? Why then?
3. What is the slope of the straight part of phosphocreatine, and what does it tell you?
:::

::: figure fig:adp-check-store {fig=b2-03-check-the-store width=1}
For @chk:adp-store. ATP and phosphocreatine in two invented muscles, computed with the three rules of @sec:adp-ten-seconds and a use of 4 mmol/L in each second.
:::
