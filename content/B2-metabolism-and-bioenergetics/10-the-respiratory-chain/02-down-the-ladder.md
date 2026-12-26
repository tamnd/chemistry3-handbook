---
title: Down the Ladder
---

## The place in the row {#sec:rsp-place-on-ladder}

Take the ladder of Chapter 4 (@fig:nad-ladder), and look only at four of its rungs: NAD at −0.32 V, Q at +0.07 V, cytochrome *c* at +0.25 V and oxygen at +0.82 V [@wikipediahalfreactions2026; @sarewicz2021; @wikipediacytochromec2026]. Now set the machines *between* the rungs.

::: figure fig:rsp-ladder {fig=b2-10-ladder-with-pumps width=1}
The chain on the ladder. Each large machine stands on a fall between two rungs. The orange plus signs are the protons that it lifts across the wall for each pair of electrons.
:::

This is the picture to remember (@fig:rsp-ladder). Complex I is the step from NADH to Q. Complex III is the step from Q to cytochrome *c*. Complex IV is the step from cytochrome *c* to oxygen. The order of the chain is the order on the ladder, and the *height* of a fall says how much work can come out of it.

::: example ex:rsp-three-falls (Three falls)
What are the three falls worth for the two electrons of one NADH?

*Solution.* With @eq:nad-volts-to-kilojoules:

| Machine | From | To | Fall | Worth for 2 electrons |
| --- | --- | --- | ---: | ---: |
| Complex I | NADH, −0.32 V | Q, +0.07 V | 0.39 V | 75 kJ/mol |
| Complex III | $\ce{QH2}$, +0.07 V | cytochrome *c*, +0.25 V | 0.18 V | 35 kJ/mol |
| Complex IV | cytochrome *c*, +0.25 V | oxygen, +0.82 V | 0.57 V | 110 kJ/mol |

*Check.* The falls add to 1.14 V, and the worths add to 220 kJ/mol. This is the direct way from NADH to oxygen. It must be so, for a height does not depend on the stairs.
:::

::: figure fig:rsp-three-falls {fig=b2-10-sizes-of-three-falls width=1}
The three falls, and beside them the small one of Complex II. All values are standard values at pH 7, for two electrons.
:::

And Complex II? From succinate (+0.03 V) to Q (+0.07 V) the fall is only 0.04 V. That is worth 7.7 kJ/mol. It is enough to go forward, and for nothing else.

## How large is the current? {#sec:rsp-current}

::: example ex:rsp-current (A current without a wire)
The invented person of Chapter 1 uses 21.7 mol of $\ce{O2}$ in a day. How large is the current of electrons to it, and what power comes with 1.14 V?

*Solution.* Each $\ce{O2}$ takes four electrons, and a mole of electrons has the charge $F$ = 96,485 C. A day has 86,400 s.
$$ I = \frac{21.7 \times 4 \times 96{,}485}{86{,}400} = 97\ \mathrm{A}, \qquad P = 97\ \mathrm{A} \times 1.14\ \mathrm{V} = 110\ \mathrm{W} . $$

*Check.* From the food, Chapter 1 found 116 W for the same person. The two numbers were made in different ways, one with a table of foods and one with a voltage. They differ by 5 percent. The 116 W count heat. The 110 W count Gibbs energy, and only on the part of the way behind NADH. We also said that all electrons come over NADH, and some enter at Q.
:::

So nearly all that you get from food goes through this wall. It does not flow in one place. The 97 A are spread over all the mitochondria of a body, and in each single machine only few electrons a second go by (@exr:rsp-how-many-machines).

## The iron that does not hold oxygen {#sec:rsp-haem}

How does cytochrome *c* carry its electron? You met its haem in Chapter 4 (@sec:nad-haem), and the haem of the blood in B1 (@sec:hbn-haem). Let us look at the place itself.

::: figure fig:rsp-haem-takes-one {fig=b2-10-haem-takes-one width=1}
The haem of cytochrome *c*, drawn from the measured places of its atoms (1HRC). Four nitrogen atoms of the ring hold the iron. A histidine holds it from one side, and a methionine from the other.
:::

We have measured in the structure [@bushnell1990]. The four nitrogen atoms are 1.95 to 2.04 Å from the iron. The nitrogen of histidine 18 is 2.04 Å away, and the sulfur of methionine 80 is 2.32 Å away. So the iron has six partners, and no seat is free. An $\ce{O2}$ that comes by finds no room. In haemoglobin the sixth seat is free, and there $\ce{O2}$ sits down.

The same ring, then, and two jobs. *One free seat* makes a carrier of oxygen. *No free seat* makes a carrier of electrons:

$$ \ce{Fe^3+ + e- <=> Fe^2+} . $$

::: figure fig:rsp-cytochrome-turn {fig=b2-10-cytochrome-c-to-turn width=1 interactive=cytochrome-c-to-turn}
Cytochrome *c* as a thread with its haem. On the site you can turn it. Look for the edge of the haem that comes near the surface: there the electron gets in and out.
:::

Turn it in @fig:rsp-cytochrome-turn. The haem is wrapped in protein, but one of its edges reaches nearly to the surface. Why there? An electron can jump about 14 Å at most (@sec:nad-how-far). A haem in the very centre of a large ball would be out of reach. Cytochrome *c* must lay this edge against its partner, first at Complex III and then at Complex IV.

## Where your breath ends {#sec:rsp-breath}

Here is a question that many people answer wrongly, after years of school. You breathe in $\ce{O2}$, and you breathe out $\ce{CO2}$. *Does the oxygen that you breathe in become the oxygen in $\ce{CO2}$?*

::: figure fig:rsp-atom-of-breath {fig=b2-10-atom-of-breath width=1}
Two marked oxygen atoms come in as $\ce{O2}$ and end in two molecules of water. The oxygen atoms of $\ce{CO2}$ come from food and from water.
:::

No! Mark the two atoms of an $\ce{O2}$ in your mind (@fig:rsp-atom-of-breath), and follow them. At Complex IV each of them gets two electrons and two H⁺ and becomes a *water*:

$$ \ce{O2 + 4 e- + 4 H+ -> 2 H2O} . $$ {#eq:rsp-oxygen}

The $\ce{CO2}$ was made long before, in other rooms and by other enzymes, out of the carbon and oxygen atoms of food and of water (Chapter 7). When the oxygen of your breath comes into play, the carbon has already left. The two gases meet in the lung, on the way out and on the way in. Nowhere does one become the other.

*Is that the last word on the marked atom?* Not quite. Water and $\ce{CO2}$ can make carbonic acid and fall apart again. In carbonic acid all oxygen atoms are bound to one carbon atom. So a marked atom can move from the water into a $\ce{CO2}$ afterwards. But then it comes from the *water*, and its way led through Complex IV first.

::: check chk:rsp-falls
@fig:rsp-check-falls has a chain that we invented, with three carriers X, Y and Z and a last taker.

1. In which order do the electrons pass the carriers?
2. Which of the falls is the largest?
3. What is the whole way worth for two electrons?
4. Somebody takes Y away. Which carriers fill up, and which ones run empty?
:::

::: figure fig:rsp-check-falls {fig=b2-10-check-falls width=1}
For @chk:rsp-falls. An invented chain on a scale of volts at pH 7.
:::
