---
title: Iodine, the Middleman
---

A chemist who wants to count dichromate, oxygen, chlorine, iodate or copper(II) could learn five methods. Most learn one. They let the substance make iodine, and then they count the iodine.

::: definition def:rdx-iodometry (Iodometry) {lean="none: a definition of a method, with nothing to prove"}
In **iodometry** the analyte takes electrons from iodide, which is there in excess. The iodine that forms is titrated with thiosulfate.
:::

@fig:rdx-made-and-counted shows the two halves of the method. Dilute iodine can also go straight onto a substance that gives electrons. Many books call this direct way iodimetry, with one letter changed. It comes in Section 8.5.

::: figure fig:rdx-made-and-counted {fig=a1-08-iodine-made-and-counted width=1}
The two halves of iodometry. On the left the analyte makes iodine from more iodide than it can use. On the right thiosulfate from the burette counts the iodine.
:::

Notice what you do not have to know: the amount of iodide. A person with a spoon can throw in twice as much, and the result stays the same. Only the analyte decides how many electrons leave the iodide. The rest of the iodide stands and waits.

## Why so much iodide? {#sec:rdx-triiodide}

If it need not be exact, why do the recipes ask for so much of it? Because iodine dissolves badly in water. But an iodine molecule and an iodide ion hold on to each other, and together they make an ion that dissolves well (@fig:rdx-triiodide):
$$ \ce{I2 + I- <=> I3-} $$ {#eq:rdx-triiodide}

::: figure fig:rdx-triiodide {fig=a1-08-triiodide-holds-iodine width=0.8}
An iodine molecule, and the triiodide ion that it forms with iodide. The ion is a straight row of three atoms.
:::

So the brown in the flask is mostly triiodide [@harvey94]. For the account nothing changes. One $\ce{I3-}$ holds one $\ce{I2}$, and it takes two electrons to become three iodide ions. This chapter writes $\ce{I2}$, as most people do, and means both.

## Where the thiosulfate gets its number {#sec:rdx-standard}

Thiosulfate cannot be weighed in as a standard. Its solution slowly decomposes, and some bacteria even live on it [@harvey94]. So its concentration is measured, with a substance that can be trusted. One of these is potassium dichromate. NIST sells a bottle of 60 g with a certificate: 99.9954 percent, with an expanded uncertainty of 0.0044 percent. It asks for portions of 250 mg or more [@srm136f].

::: example ex:rdx-dichromate (A number for the burette)
Dichromate is poisonous and can cause cancer. The weighing and the titration belong in a supervised laboratory, and here you do the sum.

A portion of 0.2551 g is weighed. With $M = \qty{294.18}{g/mol}$ this is
$$ n = \frac{\qty{0.2551}{g} \times \qty{0.99995}{}}{\qty{294.18}{g/mol}} = \qty{0.8671}{mmol}. $$
Each dichromate ion takes six electrons, by way of the iodine, and each thiosulfate gives one. So the flask needs
$$ 6 \times \qty{0.8671}{mmol} = \qty{5.203}{mmol} $$
of thiosulfate. The burette shows 47.30 mL at the end. The concentration is $5.203/47.30 = \qty{0.1100}{mol/L}$.
:::

The burette now has a number, and it owes this number to the dichromate. Each result of the next weeks hangs on that one bottle.

## From brown to nothing {#sec:rdx-starch}

How do you see the end? Iodine helps by its own colour (@fig:rdx-straw). At the start the flask is brown. Drop by drop it gets lighter, until it is as yellow as straw. A little later it is colourless, but nobody can say at which drop. A pale yellow that disappears is a bad signal.

So at the straw yellow, starch goes in. The liquid turns a deep blue at once. A few drops later the blue goes away, from one drop to the next. That is the end.

::: figure fig:rdx-straw {fig=a1-08-straw-yellow-then-starch width=1}
The flask at five moments, from left to right: brown, straw yellow, blue after the starch, still blue one drop before the end, and clear. Real colours, in a drawing.
:::

What does the starch do? One of its two kinds of molecule is a long chain in the form of a coil, and the iodine lies in the tunnel inside (@fig:rdx-coil). It lies there as a row of iodine atoms with negative charge, so iodide is needed for it. How the row is built exactly is still under study [@wikipediastarchtest2026]. The colour is strong, and the eye finds it when there are only 20 µmol of iodine in a litre [@wikipediastarchtest2026].

::: figure fig:rdx-coil {fig=a1-08-coil-of-starch interactive=coil-of-starch width=0.8}
A piece of a starch chain, wound into a coil, with a row of iodine in the tunnel. You can turn the model. It is a model for the eye, and the places of the atoms are not from a measurement.
:::

@fig:rdx-three-views puts the three together: what you see, what the particles do, and what you write.

::: figure fig:rdx-three-views {fig=a1-08-three-views-iodine-end width=1}
The last drop in three views. You see the blue go away. The particles of iodine leave the coil and become iodide. The equation counts two thiosulfates for each iodine.
:::

Why not put the starch in at the start? With a brown flask there is a great deal of iodine, and it goes into the coils in such amounts that the dark stuff clumps. The iodine in the middle of a clump meets the thiosulfate late. The blue goes away, comes back after a while, and the burette has already moved on (@fig:rdx-too-early). At the straw yellow there is only a little left, and the coils give it back quickly.

::: figure fig:rdx-too-early {fig=a1-08-starch-too-early width=1}
Starch at the start and starch near the end. On the left much iodine is locked in clumps, and thiosulfate reaches only the outside. On the right a few coils hold a few iodines. A picture of the idea, not to scale.
:::

## Two holes in the row {#sec:rdx-leaks}

The law of the account asks that nobody takes coins out of the row and nobody puts some in. In an open flask both happen (@fig:rdx-leaks).

**Iodine leaves.** It is volatile, so a part of it goes into the air above the liquid. What has left is not counted. You need too little thiosulfate.

**Air comes in.** Oxygen takes electrons from iodide, slowly, and faster in acid and in strong light:
$$ \ce{O2 + 4I- + 4H+ -> 2I2 + 2H2O} $$ {#eq:rdx-air}
This iodine was not made by the analyte, and still it is counted. You need too much thiosulfate.

::: figure fig:rdx-leaks {fig=a1-08-two-leaks width=1}
The two holes. Iodine goes out into the air, and oxygen comes in and makes iodine that nobody ordered. A stopper, a cool dark place and little time close both.
:::

One loses and the other gains. Could they cancel? Sometimes they do, on a lucky day. But the two depend on different things, on the draught over the flask, on the acid, on the light. @fig:rdx-leak-clock shows an invented flask in which the two errors do not even keep their order.

::: figure fig:rdx-leak-clock {fig=a1-08-leak-clock width=1}
The error in an open flask and in a closed one, minute by minute. The numbers are invented. The rule that they show is that waiting costs more than hurrying, and that a stopper helps.
:::

The cure is cheap: a stopper on the flask, much iodide (it holds the iodine back), a dark cupboard while the iodine forms, and then a titration without a coffee break.

::: example ex:rdx-bleed (One percent into the air)
In @ex:rdx-dichromate, 1 percent of the iodine leaves before it is counted. Which way does the *concentration of the thiosulfate* go wrong?

The burette stops 1 percent early, at 46.83 mL. The amount of 5.203 mmol comes from the balance and does not change. So the concentration comes out as $5.203/46.83 = \qty{0.1111}{mol/L}$, which is 1 percent too *high*.

Next week the same burette is used for a sample. If that flask was closed, its volume is right, it is multiplied by a concentration that is too high, and the result is 1 percent too *high*. If the sample leaks as well, its volume is 1 percent too small, and the two errors cancel.
:::

That is a strange lesson. The same hole makes the standard too high and the sample too low. When both leak alike, the result is right for a reason that nobody knows. Then a careful colleague puts a stopper on the sample flask, and the results get worse! So do the standard and the sample in the same way, or close the hole in both.

::: check chk:rdx-early-or-late
@fig:rdx-check-early has four rows: a leak, in the flask of the standard or in the flask of a sample.

1. For each row, does the burette stop too early or too late?
2. Is the result for the sample too high or too low in the end? In a row with a leak in the standard, the sample itself is titrated without a fault.
3. In which row does the air help the person who wants to find much oxygen in a river?
:::

::: figure fig:rdx-check-early {fig=a1-08-check-early-or-late width=1}
For the check. Two leaks and two flasks, with empty fields.
:::
