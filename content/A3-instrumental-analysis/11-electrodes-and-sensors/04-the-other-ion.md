---
title: The Other Ion
---

## A seat for the wrong guest {#sec:sen-wrong-guest}

The skin of the glass has places for hydrogen ions. A sodium ion fits into them too, but badly. In lemonade this never matters, because hydrogen ions are there in good number. In a strong base there are hardly any. A sodium ion now sits down where nobody else comes (@sec:wal-glass-errors).

::: figure fig:sen-other-ion-at-the-wall {fig=a3-11-other-ion-at-the-wall width=1}
The skin of the glass, a sketch. Hydrogen ions sit in most places. In one place there is a sodium ion, and the glass cannot tell the meter which of the two made the voltage.
:::

For the meter both are the same thing: a positive charge in a place. The selector has let the wrong one pass. You have met this in every chapter. A filter lets stray light through, a column does not part two hills, and four rods let a second ion with the same mass go by.

Here the wrong guest has a number.

::: definition def:sen-selectivity-coefficient (Selectivity coefficient) {lean="none: a definition"}
The **selectivity coefficient** $K_{ij}$ of an electrode for the ion $i$ says how strongly it answers to the other ion $j$. With $K_{ij} = 0.01$ an ion $j$ of the same charge counts like a hundredth of an ion $i$. The smaller the number, the better the electrode.
:::

In the volumes on reactions the word *selectivity* means a share of products. Here it is an answer to a rival, and a small number is good.

::: law law:sen-other-ion (The other ion is added) {lean="none: a rule from measurements; P7 has a reason for glass"}
An electrode for the ion $i$ with the charge $z_i$, in a solution with the activity $a_i$ and with a rival $j$, behaves as if the activity were
$$ a_i + K_{ij}\,a_j^{\,z_i/z_j} . $$ {#eq:sen-other-ion}
:::

The power looks strange, and most of the time it is 1. It is there for ions with different charges. For a calcium electrode with sodium as the rival it is $2/1$: ten times more sodium disturbs a hundred times more.

P7 has a reason for this rule at the glass, with places that are all alike (@law:wal-selectivity). For real membranes it is a rule that fits roughly. The numbers in tables were found by measuring, and David Harvey warns that your own electrode can have another one [@harveyacpotentiometry2026].

::: example ex:sen-sodium-error (Sodium in a strong base)
A glass has $K = 10^{-12}$ for sodium. A solution of lye has pH 13 and 1 mol/L of sodium ions. What does the meter show? Take activities equal to concentrations. Lye of this strength burns skin and eyes, and this example is a sum on paper.

*At pH 13:* the glass feels $10^{-13} + 10^{-12} \times 1 = 1.1 \times 10^{-12}$. The meter shows 11.96. It is wrong by a whole unit, and it calls the lye ten times too weak.

*At pH 9 with the same sodium:* $10^{-9} + 10^{-12}$. The meter shows 9.00. Here the sodium adds a thousandth, and nobody can see it.
:::

::: figure fig:sen-sodium-error {fig=a3-11-sodium-error width=1 interactive=add-the-other-ion}
The pH that is read against the true one, for a glass with $K = 10^{-12}$ and 1 mol/L of sodium, computed. The line is right up to 11 and bends away above it. On the screen you add sodium and see the bend move.
:::

Real glasses behave so. The error is usually seen above pH 12, with sodium from 0.1 mol/L on [@wikipediaglasselectrode2026]. An electrode that lies in this way always lies to the same side. The other ion is *added*, so there seems to be too much, and the pH is too low.

## Ladder of rivals {#sec:sen-ladder}

::: figure fig:sen-selectivity-ladder {fig=a3-11-selectivity-ladder width=1}
Ten selectivity coefficients of different membranes, in steps of ten. Left of the line at 1 the electrode answers more strongly to its own ion. Right of it the rival wins. Approximate values from a textbook [@harveyacpotentiometry2026].
:::

Read the ladder in @fig:sen-selectivity-ladder from the bottom. The glass for hydrogen ions is a wonder: it sees one hydrogen ion among a hundred thousand million sodium ions. No other membrane comes near it. The plastic for calcium takes 31 magnesium ions for one calcium ion.

And at the top stand electrodes that love the rival more than their own ion. An electrode for chloride answers to iodide a million times more strongly. Is it useless? In a glass of salt water without iodide it works well. The number does not say "good" or "bad". It says what must *not* be in your sample.

::: example ex:sen-magnesium-in-hard-water (Magnesium in a calcium reading)
A calcium electrode has $K = 0.032$ for magnesium. How much too high does it read?

*Hard water:* 1.0 mmol/L of calcium and 0.5 mmol/L of magnesium. The rival adds $0.032 \times 0.5 = 0.016$ mmol/L, so 1.6 percent. This is less than the error of half a millivolt.

*Water with little calcium:* 0.1 mmol/L of calcium and 1.0 mmol/L of magnesium. The rival adds 0.032 mmol/L, so 32 percent.

The electrode is the same one. The *sample* has made it bad.
:::

## If it were not there {#sec:sen-if-not-there}

Here is the question of the volume again. What would the number be if the ion were not there?

For a balance the answer is a zero. For an electrode it is never a zero. Take the calcium away, and the magnesium still makes a voltage. The meter shows a number, and it looks like every other number.

So make a sample *with* the other ion and *without* the first one. What the electrode shows there is its floor. All readings near this floor belong to the rival. A cup of pure water is no good for this, because in pure water the rival is missing too.

::: check chk:sen-where-it-lies
Use @fig:sen-check-where-it-lies. One pH stick with $K = 10^{-12}$ for sodium was in four cups.

1. In which cups is the reading right to 0.1?
2. In which cup is it worst, and to which side?
3. Which cup would you take to find the floor of the stick?
4. Somebody wants an electrode for sodium. Which of the four cups shows that such a glass is possible?
:::

::: figure fig:sen-check-where-it-lies {fig=a3-11-check-where-it-lies width=1}
For @chk:sen-where-it-lies. Four cups with their true pH and their sodium. The last column is for you.
:::
