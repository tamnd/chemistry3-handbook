---
title: What Each Drop Does
---

## Forty-nine lazy drops? {#sec:abt-lazy}

Let us keep the books of the red flask. At the start it has $25 \times 0.0099 = 0.2475$ mmol of $\ce{H3O+}$, which is 247.5 µmol. Each drop brings $0.05 \times 0.10 = 0.005$ mmol, or 5.0 µmol, of $\ce{OH-}$. In the flask there is one reaction and no other:

$$ \ce{H3O+ + OH- -> 2 H2O} . $$ {#eq:abt-one-reaction}

It is complete for all practical purposes, and it is over as soon as the drop is mixed in. @fig:abt-three-views follows one drop.

::: figure fig:abt-three-views {fig=a1-05-three-views-one-drop width=1}
One drop in three views. In a small piece of the flask, each hydroxide ion finds an oxonium ion and becomes water. The sodium and the chloride do nothing.
:::

So the first drop removes 5 µmol of $\ce{H3O+}$. The tenth drop removes 5 µmol, and the forty-ninth, too. The lazy drops worked exactly as hard as the famous one. Here is the account.

| Drops | $\ce{H3O+}$ left, in µmol | pH |
| --- | --- | --- |
| 0 | 247.5 | 2.00 |
| 1 | 242.5 | 2.01 |
| 10 | 197.5 | 2.11 |
| 20 | 147.5 | 2.25 |
| 30 | 97.5 | 2.43 |
| 40 | 47.5 | 2.75 |
| 45 | 22.5 | 3.08 |
| 48 | 7.5 | 3.56 |
| 49 | 2.5 | 4.04 |
| 50 | none, and 2.5 of $\ce{OH-}$ too much | 9.96 |
| 51 | none, and 7.5 of $\ce{OH-}$ too much | 10.43 |

Read the middle column. It goes down like stairs, always by the same step. Now read the last one. It sleeps for forty-five drops, and then it runs away. Where does the difference come from?

It comes from the pH itself. The pH is a logarithm (@def:pro-ph). It does not ask how much you take away. It asks *by what factor* the concentration falls. The first drop took 5 of 247.5, and this is a factor of 1.02. The forty-ninth drop took 5 of 7.5, which left a third: a factor of 3. The same 5 µmol are nothing to a rich flask, and to a poor one they are nearly everything. And the fiftieth drop takes the concentration of $\ce{H3O+}$ down by a factor of 830,000. In @fig:abt-same-work the work of the drops and their pH stand together.

::: figure fig:abt-same-work {fig=a1-05-each-drop-the-same-work width=1}
The bars show what each drop does: always 5 µmol of protons. The line is the pH after the drop. Computed for the flask of the opening.
:::

So the cliff is not made by a fast reaction, by a stronger drop or by the dye. It is made by the way we write the result. If you draw the amount of $\ce{H3O+}$ against the drops, you get a straight line that comes down to zero and stops, with no cliff anywhere.

Is the cliff then a trick of the paper? Not only. The dye feels it, too. Litmus is an acid with two colours, and whether a dye molecule has its proton depends on the ratio of $[\ce{H3O+}]$ to the constant of the dye (@eq:buf-indicator). Ratios are what a logarithm shows. A molecule of the dye does not notice whether the flask lost 5 µmol. It notices that there is a thousand times less than before.

## Three names {#sec:abt-names}

We need three words now, and two of them are often mixed up.

::: definition def:abt-titration (Titration) {lean="none: a definition of a method"}
In a **titration** a solution of known concentration, the titrant, is added in small steps to the analyte until the two have reacted completely. The amount of titrant gives the amount of analyte.
:::

::: definition def:abt-equivalence-point (Equivalence point) {lean="none: a definition; the amounts are those of the balanced equation"}
At the **equivalence point** the amount of titrant that was added is the amount that the balanced equation asks for, not more and not less. Its volume is $V_\mathrm{e}$.
:::

::: definition def:abt-end-point (End point) {lean="none: a definition; it names an observation"}
The **end point** is the point where somebody stops, because a sign has appeared: a colour, a jump on a meter, a cloud in the liquid.
:::

The equivalence point is a fact about the reaction. Nobody has ever seen one. The end point is an event for an eye or an instrument, and it has a time and a witness. A good titration brings the two so near to each other that the difference does not matter. But they are not one thing, and most of this chapter is about the space between them.

In the red flask the equivalence point is at $247.5/100 = 2.475$ mL. This is 49.5 drops, so it lies in the middle of drop number 50. The end point is at 50 drops, 2.500 mL. The difference is half a drop, one percent of the whole. With drops of this size, nobody can do better with so small a volume. There are two ways out: let the titration need more titrant, or make the drops smaller. @fig:abt-burette-balance has a third one.

::: figure fig:abt-burette-balance {fig=a1-05-burette-and-balance width=1}
One titration, read in two ways. The burette gives a volume with an uncertainty of about 0.02 mL. The balance gives the mass that left the bottle, and it does not care about drops that hang on the wall or about the temperature. The readings are invented.
:::

The third way is on the right side of the figure. Do not read the volume at all. Weigh the titrant before and after. One drop has a mass of about 0.05 g, and a scale that shows 0.01 g sees a fifth of a drop. We shall use this for the lemon.

## Five places in the flask {#sec:abt-five-places}

A strong acid is a simple flask, because there is one thing to count. Most acids in food, in rivers and in medicine are weak. So here is the flask of this chapter, and you will meet it often: 25.00 mL of ethanoic acid with 0.100 mol/L, and sodium hydroxide with 0.100 mol/L. P2 gave you the curve and some short rules for it (@fig:buf-titration-weak). Here we look at the crowd.

::: definition def:abt-titration-curve (Titration curve) {lean="none: a definition"}
A **titration curve** shows the pH in the flask against the volume of titrant that was added.
:::

::: example ex:abt-ethanoic (Five places)
The flask has 2.500 mmol of ethanoic acid, $\ce{CH3COOH}$, with $\mathrm{p}K_\mathrm{a} = 4.757$ [@harveyacpka2026]. What is in it at five places?

| Titrant, in mL | pH | $\ce{CH3COOH}$, in mmol | $\ce{CH3COO-}$, in mmol | free $\ce{OH-}$, in mmol |
| --- | --- | --- | --- | --- |
| 0 | 2.88 | 2.467 | 0.033 | 0.000 |
| 12.50 | 4.76 | 1.249 | 1.251 | 0.000 |
| 24.90 | 7.15 | 0.010 | 2.490 | 0.000 |
| 25.00 | 8.73 | 0.0003 | 2.4997 | 0.0003 |
| 25.10 | 10.30 | 0.000 | 2.500 | 0.010 |

*At the start* 1.3 percent of the molecules have lost their proton.

*Half way* there are as many molecules as ions. The pH is the constant of the acid.

*Shortly before the end* one molecule in 250 is left. The next 0.1 mL will take it.

*At the equivalence point* nearly everything is ethanoate. A few ions, about one in 9000, have taken a proton from water, and each left a hydroxide ion behind. So the solution is slightly basic, although nobody added too much.

*Past it* the acid is gone. The extra 0.10 mL has 0.010 mmol of hydroxide, and it stays.
:::

@fig:abt-five-places counts the particles at each of these places.

::: figure fig:abt-five-places {fig=a1-05-five-places-in-the-flask width=1}
The crowd at the five places. Each picture has 250 particles of the acid, in its two forms, and in the last one a hydroxide ion that found no partner. The water and the sodium are left out.
:::

Look at the last three pictures. They are nearly the same! One particle in 250 has changed. This is the whole content of the cliff: the pH goes from 7.15 to 10.30, and hardly anything has happened in the flask. A photograph of the molecules would show you nothing. The pH shows it, because it looks only at the rare ones.

That is the good news for the method. The most sensitive place of the curve is where the last trace of the analyte disappears, and this is the place that we want to find.

In @fig:abt-one-drop you can walk along the curve yourself.

::: figure fig:abt-one-drop {fig=a1-05-one-drop-one-point interactive=one-drop-one-point width=1}
The flask of @ex:abt-ethanoic and its curve. In print you see three stops. In the web edition you move the volume in steps of 0.1 mL.
:::

::: check chk:abt-in-the-flask
@fig:abt-check-flask shows four crowds from one titration of a weak acid with a strong base.

1. Put them in the order in which they appear.
2. At which of the four is the pH equal to the $\mathrm{p}K_\mathrm{a}$ of the acid?
3. In the red flask of the opening, the drops are made half as large. Compute the pH after drops 98, 99 and 100. Which of the three is the equivalence point, and did the smaller drops make the cliff higher?
:::

::: figure fig:abt-check-flask {fig=a1-05-check-what-is-in-the-flask width=1}
For the check. The full circles are molecules of the acid, the open circles are its ions, and the small dark dots are hydroxide ions.
:::
