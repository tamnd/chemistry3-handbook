---
title: The First New Nuclei
---

For many centuries people tried to make one element out of another. They heated, mixed and dissolved. A flame gives an atom less than one electronvolt. What holds a nucleus together is counted in millions of them. *They knocked at the right house with a feather.*

## The two sums once more {#sec:mkn-two-sums}

The first one who got in was Ernest Rutherford. In 1919 he reported what happens when alpha particles fly through nitrogen: now and then a fast hydrogen nucleus comes out, a proton [@wikipedianuclearreaction2026]. It cannot come from the alpha particle, which is helium. It came out of the nitrogen.

What is left behind? He could not see it. But the two sums know it. The numbers of protons and the mass numbers are the same before and after (@law:dec-two-sums):

$$ {}^{14}_{7}\mathrm{N} + {}^{4}_{2}\mathrm{He} \to {}^{17}_{8}\mathrm{O} + {}^{1}_{1}\mathrm{p} . $$ {#eq:mkn-nitrogen}

At the bottom $7 + 2 = 8 + 1$. Element 8 is oxygen. At the top $14 + 4 = 17 + 1$. So it is oxygen-17, a rare oxygen that is not radioactive at all.

::: definition def:mkn-nuclear-reaction (Nuclear reaction) {lean="none: a definition"}
In a **nuclear reaction** a particle or a nucleus meets a nucleus, and other nuclei or particles come out. The sum of the protons and the sum of the mass numbers are the same before and after.
:::

A decay needs no partner, a nuclear reaction does. One falls by itself, the other one is pushed. The same two sums hold for both. @fig:mkn-sums shows them as an account.

::: figure fig:mkn-sums {fig=p10-10-sums-in-a-reaction width=1}
The reaction of 1919 as an account. Protons are filled discs, neutrons are open ones. Nine protons go in and nine come out. Nine neutrons go in and nine come out. They are only sorted in another way.
:::

Compare this with a chemical equation. There you count atoms of each element, and no atom changes its name. Here the elements change, and you count what they are made of.

::: example ex:mkn-lithium (What did they split?)
*The question.* In 1932 John Cockcroft and Ernest Walton let fast protons fly at lithium-7. From each hit came two particles of the same kind, and nothing else. What were they?

*Guess first.* Seven and one make eight, and eight can be halved.

*Work.* At the top $7 + 1 = 8$, so each has the mass number 4. At the bottom $3 + 1 = 4$, so each has 2 protons. This is helium-4: two alpha particles,
$$ {}^{7}_{3}\mathrm{Li} + {}^{1}_{1}\mathrm{p} \to 2\,{}^{4}_{2}\mathrm{He} . $$

*Look back.* The papers of the time wrote that the atom had been split. It is the first reaction in which people had given the projectile its speed with a machine [@wikipedianuclearreaction2026].
:::

## The sheet that did not stop {#sec:mkn-did-not-stop}

All these reactions were over at once. A particle hits, a particle leaves, and that is the end. So it was until the beginning of 1934.

Irène Joliot-Curie and Frédéric Joliot worked in Paris with a strong source of alpha particles. They let the particles fall on aluminium and counted positrons, the light particles with a positive charge. Then the source was taken away. The positrons went on. Their number fell by half in about three minutes, and by half again in the next three [@nobeljoliotcurie1935].

This is not how a hit behaves. It is how a *clock* behaves (@law:clk-exponential), as in @fig:mkn-still-clicking. The aluminium held something that had not been there before, something that decayed by itself.

::: figure fig:mkn-still-clicking {fig=p10-10-still-clicking width=1}
Counts in each half minute, before and after the source is taken away. If only hits made the positrons, the counter would fall silent at once (dashed). It falls by half every 2.5 minutes. The curve is a model with the half-life of today, and the counts are invented.
:::

What was it? The aluminium and an alpha particle have together $13 + 2 = 15$ protons and the mass number $27 + 4 = 31$. Two ways out were known. A proton leaves, and silicon stays:
$$ {}^{27}_{13}\mathrm{Al} + {}^{4}_{2}\mathrm{He} \to {}^{30}_{14}\mathrm{Si} + {}^{1}_{1}\mathrm{p} . $$ {#eq:mkn-silicon}
Or a neutron leaves. Then all 15 protons stay, and element 15 is phosphorus:
$$ {}^{27}_{13}\mathrm{Al} + {}^{4}_{2}\mathrm{He} \to {}^{30}_{15}\mathrm{P} + {}^{1}_{0}\mathrm{n} . $$ {#eq:mkn-phosphorus}

Silicon-30 is stable and lies in every grain of sand. Phosphorus-30 lies nowhere. All the phosphorus of the Earth is phosphorus-31. The nucleus with one neutron less has too many protons, and it mends this with a positron:
$$ {}^{30}_{15}\mathrm{P} \to {}^{30}_{14}\mathrm{Si} + \mathrm{e^+} + \nu . $$
The small $\nu$ is a neutrino. It carries away energy and nothing that you have to count.

So both ways end at the same silicon-30. One goes there directly. The other one makes a stop of some minutes on the way, and at the stop the element is *phosphorus*.

## A chemist's proof {#sec:mkn-chemists-proof}

This was a story, and it hung on two sums. Was it true? The two had an idea that no physicist needs and every chemist loves. *If it is phosphorus, it must behave like phosphorus.*

Think of how little there was. Joliot spoke of less than a millionth of a billionth of a gram, "at the most a few million atoms" [@nobeljoliot1935].

::: example ex:mkn-ten-to-the-minus-sixteen (How loud is a tenth of that?)
*The question.* How many atoms are in $10^{-16}$ g of phosphorus-30, and how many of them decay in a second? The half-life is 2.50 min [@iaealivechart2026].

*Guess first.* A mole has $6 \times 10^{23}$ atoms in 30 g. So $10^{-16}$ g should still be a crowd.

*Work.* The number of atoms is
$$ N = \frac{10^{-16}\ \mathrm{g}}{\qty{29.98}{}\ \mathrm{g/mol}} \times \qty{6.022}{} \times 10^{23}\ \mathrm{mol^{-1}} = \qty{2.0}{} \times 10^{6} . $$
The decay constant is $0.6931/(150\ \mathrm{s})$ = 0.00462 per second. So @eq:clk-activity gives
$$ \mathcal{A} = \lambda N = \qty{0.00462}{}\ \mathrm{s^{-1}} \times \qty{2.0}{} \times 10^{6} = 9300\ \mathrm{Bq} . $$

*Look back.* No balance feels $10^{-16}$ g. But 9300 decays in a second fill a counter with clicks. *Short-lived atoms are few and loud.* A few million atoms are a few times this much, so the two statements of Joliot go together.
:::

Now the proof (@fig:mkn-proof). The aluminium sheet was dissolved in an acid, and a gas came off: hydrogen. If the activity belonged to the aluminium, it had to stay in the liquid with the rest of the aluminium. It did not. It left with the gas [@nobeljoliot1935]. Phosphorus can go with hydrogen into a gas, and aluminium cannot.

They had about six minutes for all of it. After six minutes 19 percent of the phosphorus-30 is left. This was work of a radiation laboratory, done by people who had spent years with such sources.

::: figure fig:mkn-proof {fig=p10-10-a-chemists-proof width=1}
The idea of the proof. The aluminium stays in the liquid. The activity goes with the gas. So what is active is not aluminium.
:::

::: check chk:mkn-new-or-dirty
"Perhaps there was a trace of something radioactive in the aluminium from the beginning." In @fig:mkn-check-dirty you see four findings.

1. Which findings speak against this idea?
2. Which finding tells you that the new element is phosphorus or something like it, and not only that it is not aluminium?
3. Which finding would you have asked for first, and why?
:::

::: figure fig:mkn-check-dirty {fig=p10-10-check-new-or-dirty width=1}
For @chk:mkn-new-or-dirty. Four findings and three ideas. The marks are for you to set.
:::

## What came after {#sec:mkn-fifty}

The two called their new nuclei radio-phosphorus, radio-nitrogen and radio-aluminium. In December of the next year they stood in Stockholm. Others had by then used protons, deuterons and neutrons, and Joliot counted more than fifty new radioactive nuclides. This was more than people had found in the crust of the Earth [@nobeljoliot1935].

Two changes of number belong here. The lecture of 1935 gives a half-life of three minutes for the phosphorus and eleven for the nitrogen from boron [@nobeljoliotcurie1935]. Today's values are 2.50 and 9.96 minutes [@iaealivechart2026]. Nobody had cheated. A half-life that is read from clicks comes with a doubt (@def:sur-counting-statistics).

::: misconception mis:mkn-whatever-is-hit (Whatever is hit becomes radioactive)
*Why people think so.* The famous examples are the radioactive ones, and "radiation" sounds like something that sticks.

*What is wrong* (@sec:mkn-two-sums). A reaction makes *a* nucleus. It can be a stable one. Oxygen-17 in 1919, two helium nuclei in 1932 and silicon-30 in 1934 are all stable. And most radiation starts no nuclear reaction at all: it moves electrons, and they come back.

*A test.* Write the two sums, then look the new nucleus up. If it is stable, nothing goes on clicking.
:::
