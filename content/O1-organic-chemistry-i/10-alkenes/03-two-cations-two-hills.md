---
title: Two Cations, Two Hills
---

In 1922 Helen Goldstein Rafsky wrote her dissertation at Bryn Mawr College in Pennsylvania. It is about the question of our opening page: propene and hydrogen bromide, and two bromides that can form [@rafsky1922]. She did two sorts of experiments, and together they give the answer.

In the first sort she had no propene at all. She took one of the two bromides and kept it hot, at 285 to 295 °C, for about 70 hours. Then she took the other one and did the same. Both tubes had the same mixture at the end: 54.7 % of 2-bromopropane and 45.3 % of 1-bromopropane. At this heat the two can change into each other, and so the mixture shows which of them is lower. The branched one is, but not by much.

In the second sort she let propene take up the hydrogen bromide, both as liquids. If the products decide, what should come out? Again about one of each. In the tube with an excess of propene she found 2-bromopropane and nothing else. Other tubes had water in them too, and there the share of 1-bromopropane went from 3 % to about a third. Her method could be off by 10 to 15 %, as she says, and something in these tubes changed from one to the next. But no tube came near to one half.

So the flask does not ask which *product* is lower. What does it ask?

## Not the products {#sec:alk-not-products}

::: example ex:alk-not-the-product (Downhill both ways)
*Compute the heat of both additions from the heats of formation: propene +20.4, hydrogen bromide −36.3, 2-bromopropane −98.5 and 1-bromopropane −92.0 kJ/mol [@linstrom2026]. Which ratio would come out at 25 °C if the products could change into each other and only the heat counted?*

*Solution.* The start is $20.4 - 36.3 = -15.9$ kJ/mol. To 2-bromopropane it is $-98.5 + 15.9 = -82.6$ kJ/mol, and to 1-bromopropane it is $-92.0 + 15.9 = -76.1$ kJ/mol. Both ways go far down. The difference is 6.5 kJ/mol, and this is a ratio of $e^{6.5/2.48} = 14$ to 1. The authors of the heats do not agree well on the two bromides. By their numbers the difference is between 4 and 16 kJ/mol, but always in the same direction.

*Check.* At 290 °C the same difference would give only 4 to 1, and the tubes had 1.2 to 1. So heat is not all that counts. The straight chain can turn into three shapes for each one of the branched molecule, and at high temperature this helps it.
:::

Look at what this means for the first question. The heats would allow 14 to 1, and the hot tubes had 1.2 to 1. The cold tube without water had one product, and nothing else that her method could see. A product that lies 76 kJ/mol down does not climb back at room temperature, so the two bromides never have a chance to compare their heights. The choice is made earlier. @fig:alk-product-heats puts the numbers side by side.

::: figure fig:alk-product-heats {fig=o1-10-product-heats-do-not-decide width=1}
What the heights of the products would give, and what was found [@rafsky1922].
:::

## Two cations {#sec:alk-two-cations}

Follow the pair. The cloud lies over two carbon atoms, and the proton can go to either of them. Suppose that it goes to the end of the chain. Then the middle carbon atom has lost its share, and the plus sign is in the middle: $\ce{CH3-CH^+-CH3}$. This is a *secondary* cation, with two alkyl groups at the poor place. Now suppose that the proton goes to the middle. Then the plus sign is at the end: $\ce{CH3-CH2-CH2+}$. This is a *primary* cation, with one alkyl group.

You know the order from the head of the volume: tertiary, secondary, primary. How large are the steps? In the gas one can measure how much heat comes out when a proton joins a molecule. With ethene it is 680.5 kJ/mol, and a primary cation forms. With propene it is 751.6, and with 2-methylpropene, which gives a tertiary cation, it is 802.1 kJ/mol [@linstrom2026]. So one more alkyl group is worth about 70 kJ/mol at first, and then about 50. These numbers are not pure steps between cations: they also hold the small differences between the alkenes, and in the gas the cation from ethene has a bridge.

In a liquid the steps are smaller, because the neighbours help each cation, and they help the poorest one most. But compare 70 with the 6.5 kJ/mol between the products. That is another world. In @fig:alk-two-hills you see both ways, drawn like the two hills of @sec:hil-two-hills: one valley at the start, and two ways out.

::: figure fig:alk-two-hills {fig=o1-10-two-hills-from-propene width=1}
Two ways out of one valley. The first hill of each way leads to a cation. The better cation lies lower, and the hill before it is lower too. The ends are measured heats, and the hills and the valleys of the cations are drawn.
:::

Why does a lower cation have a lower hill? The step to the cation goes up. The top of a hill lies near the higher side, so at the top the molecule is already nearly a cation (@sec:hil-near-in-height). What helps the cation, helps the top. And the ratio of the two products follows from the difference of the two tops. A difference of 8.6 kJ/mol is enough for 97 to 3. That is only a small part of the 71.

@fig:alk-hbr-steps has the arrows of the way that wins. In step 1 the pair of the cloud takes the proton, and the old pair of $\ce{H-Br}$ stays with bromine. In step 2 a lone pair of the bromide ion goes to the poor carbon atom.

::: figure fig:alk-hbr-steps {fig=o1-10-hbr-step-by-step width=1}
Propene and hydrogen bromide in two steps. The step to the cation is the slow one. The charges add up to zero in each state.
:::

With @fig:alk-cation-chooser you can try the other choice. Put the proton on one carbon atom or on the other, and look at which cation is left.

::: figure fig:alk-cation-chooser {fig=o1-10-cation-chooser width=1 interactive=cation-chooser}
Three alkenes and the two places for the proton in each. The rank of the cation follows from the number of its alkyl groups.
:::

## The sentence of 1870 {#sec:alk-sentence}

::: model mod:alk-markovnikov (Where the proton goes) {lean="none: a rule from experiment, with a model behind it"}
When an acid $\ce{HX}$ joins an alkene over a cation, the proton goes to that carbon atom which leaves the *better cation*. X goes to the carbon atom with the plus sign. For an alkene with only alkyl groups, this means: H goes to the carbon atom that has more hydrogen atoms already. In this short form it is called the **Markovnikov rule**.

*Where it holds:* for steps over a cation. *Where it says nothing:* when both cations are equally good. *Where it fails in the short form:* when something else than an alkyl group helps the cation.
:::

Vladimir Markovnikov wrote it down in Russian in 1869, and in German a year later [@markownikoff1870; @lewis2020]. In English his sentence is this. "When an unsymmetrical hydrocarbon combines with a halogen hydride, the addition will take place in such a way that the halogen is joined to the least hydrogenated carbon atom; that is, to that carbon atom which is most under the influence of other carbon atoms" [@rafsky1922, pages 13 and 14]. Read the second half again. Nobody knew electrons at that time, and nobody had thought of a cation of carbon. But he put his finger on the other carbon atoms and not on the hydrogen. @fig:alk-sentence shows how long the reason took.

::: figure fig:alk-sentence {fig=o1-10-sentence-of-1870 width=1}
A sentence, and the reason that came after it.
:::

::: misconception mis:alk-law-of-hydrogens (The rule is about hydrogen atoms)
*"H goes where H is. That is a law."* It is easy to say, and it works for a long row of alkenes. In interviews, students could name the steps of an addition, but many had trouble with what makes a cation good, and often they used the count of neighbours in the wrong way [@finkenstaedtquinn2020].

Look at the alkene in @fig:alk-error-sentence. Both carbon atoms of the double bond have *one* hydrogen atom, so the sentence is silent. The cations are not silent. In one of them the plus sign stands beside a ring of benzene, whose own cloud helps. The hydrogen atoms were only a sign for the alkyl groups. Ask for the cation, as in @sec:alk-two-cations.
:::

::: figure fig:alk-error-sentence {fig=o1-10-error-sentence-without-reason width=1}
One alkene, two cations. Counting hydrogen atoms gives no answer here. The cation does.
:::

::: misconception mis:alk-lower-product-wins (The lower product is the main product)
*"2-Bromopropane is more stable, so more of it forms."* The first half is true and the second half is true, but the word "so" is wrong. When 36 students were asked about energy profiles, many mixed up what a top tells and what a valley tells [@popova2018]. The depth of the last valley tells how much heat comes out. The height of the first top tells how fast it goes, and which way is taken.

Often the better cation also gives the lower product, and then the wrong reason gives the right answer. That is why the error lives so long. In the tubes of @sec:alk-not-products you can see the difference. Products that change into each other gave nearly one to one. Products that could not go back gave one only.
:::

Something else in the dissertation did not fit. When she mixed propene and hydrogen bromide as *gases* in glass bulbs, most of the product was 1-bromopropane, the wrong one. She looked for the cause in the glass and did not find it. Eleven years later others had it [@kharasch1933]. In that case the proton does not come first at all, and no cation forms. The puzzle has a chapter of its own, Chapter 12.

## The charge that moves {#sec:alk-moves}

3-Methylbut-1-ene takes up hydrogen bromide. You know what to do. The proton goes to the end, the plus sign is on the second carbon atom, and bromide goes there. The product should be 2-bromo-3-methylbutane. But an open textbook says that little or none of it forms. Most of the product is something else: 2-bromo-*2*-methylbutane [@soderberg2022rearrangement]. The bromine sits on a carbon atom that never had a double bond. How did it get there?

Look at the cation in the second state of @fig:alk-hydrogen-moves. The plus sign is on a secondary carbon atom. Its neighbour carries two groups $\ce{CH3}$ and one hydrogen atom. If this hydrogen atom goes over *with its pair*, it fills the poor place. Now the neighbour is poor. But the neighbour has three alkyl groups. The secondary cation has become a tertiary one.

::: figure fig:alk-hydrogen-moves {fig=o1-10-hydrogen-moves-over width=1}
A hydrogen atom moves to the next carbon atom and takes its pair along. The cation is lower in energy afterwards. The bromide ion can come before or after.
:::

::: definition def:alk-rearrangement (Rearrangement) {lean="none: a definition, with nothing to prove"}
In a **rearrangement** an atom or a group moves to another place in the same molecule. Beside a cation it takes its pair along, and the plus sign goes to the atom that it has left.
:::

There are always two possibilities now, and they race. The bromide ion can come at once, or the hydrogen atom can move first. With this alkene the move wins most of the time. We have found no measured ratio that we could print. When you foretell an addition over a cation, look at the neighbours each time. Is there one that would be a better place for the plus sign? Then name both products, and say that the second one can be the main one.

::: check chk:alk-where-h-goes
Six alkenes in @fig:alk-check-where take up hydrogen bromide over a cation. Mark the carbon atom that gets the proton. For which one can you not decide, and for which one do you expect a rearrangement?
:::

::: figure fig:alk-check-where {fig=o1-10-check-where-does-h-go width=1}
Six alkenes. Where does the proton go?
:::
