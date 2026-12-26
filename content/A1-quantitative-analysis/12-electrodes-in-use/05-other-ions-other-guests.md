---
title: Other Ions, Other Guests
---

The ball of glass has places on which protons sit down. Could you make a skin with places for another ion? Then the same box and the same line would measure fluoride, or calcium, or potassium.

## A door for one ion {#sec:elc-doors}

You can, and the plan of the stick stays the same. Only the thin wall at its end is another one (@fig:elc-doors). It must do two things. Ions of one kind sit down on it or go into it easily. And all others stay out.

::: figure fig:elc-doors {fig=a1-12-doors-for-one-ion width=1}
A wall that lets one kind of ion in. The ions that sit in the wall leave their partners behind in the water, and this makes the voltage. A drawing with few ions; the numbers and sizes are not to scale.
:::

There are three common walls [@harveyacpotentiometry2026].

- *A wire of the metal itself.* For silver ions you need no wall at all. A bare silver wire answers to silver. It also answers to chloride, bromide and iodide, because these decide how many silver ions are left.
- *A crystal.* For fluoride the wall is a slice of lanthanum fluoride with a little europium in it. Fluoride ions can jump from hole to hole in this crystal, and few other ions fit in.
- *A plastic film with a guest house.* For potassium or calcium one takes a soft plastic and dissolves a large molecule in it that holds this ion and few others. For potassium this is valinomycin, a ring that some bacteria make, and a strong poison [@wikipediavalinomycin2026].

@fig:elc-ring has a smaller ring that does the same, crown ether 18-crown-6. Six oxygen atoms look to the middle, and a potassium ion fits in between them. A sodium ion is smaller than the hole. In water each ion wears a coat of water molecules, and it goes into the ring only if the ring pays for the lost coat. This ring pays well for potassium.

::: figure fig:elc-ring {fig=a1-12-ring-for-potassium interactive=ring-for-potassium width=1}
A ring that holds a potassium ion, from above and from the side. The six oxygen atoms (red) are 2.78 to 2.81 Å from the potassium. Places of the atoms from a crystal at 170 K [@cod2013646]. In the web edition you can turn it.
:::

## Who else answers {#sec:elc-rivals}

No door is perfect. At some amount another ion comes in as well, and the meter cannot tell you so. It shows one voltage, and the voltage has no name on it.

So each electrode comes with a list of rivals. Behind each rival stands a number, the [selectivity coefficient]{.idx}. It says how much one unit of the rival counts for. An electrode for potassium has the number 1.9 for rubidium. So one millimole of rubidium looks like 1.9 millimoles of potassium. For caesium the number is 0.38, and for lithium 0.0001 [@harveyacpotentiometry2026]. What counts is the number *times* the amount of the rival. (For a rival with another charge, the amount gets a power as well.)

::: figure fig:elc-rivals {fig=a1-12-who-else-answers width=0.98}
How much one unit of a rival counts for, at three electrodes. The axis goes in factors of ten. Right of the line at 1, the rival is seen better than the ion that you look for. Data: [@harveyacpotentiometry2026].
:::

Read @fig:elc-rivals from the right. The electrode for chloride sees iodide a million times better than chloride. So in the presence of iodide it is an electrode for iodide, whatever is printed on it. The electrode for fluoride is the most faithful one. Its only rival of weight is hydroxide, with 0.1. In a tap water at pH 7 there is $10^{-7}$ mol/L of hydroxide, which counts for $10^{-8}$. Against $5 \times 10^{-5}$ mol/L of fluoride this is nothing. At pH 11 it counts for $10^{-4}$, and the answer is nonsense.

The glass for pH has a rival, too. For the recipe of @sec:elc-ball, a sodium ion counts for $10^{-11}$ of a hydronium ion. At pH 7 nobody notices. But in a base of pH 13 with \qty{0.1}{mol/L} of sodium, the sodium counts for $10^{-12}$, and there is only $10^{-13}$ of hydronium. The meter reads 12, and it looks as calm as ever. The better glasses of today have smaller numbers.

## Fluoride, step by step {#sec:elc-fluoride}

How would a laboratory measure the fluoride in toothpaste? The electrode is faithful. What else can go wrong?

*The ion may hide.* An electrode sees only free ions. Below pH 4 fluoride takes a proton and becomes HF, which the crystal does not feel. Iron(III) and aluminium ions bind it, too. So the sample gets a buffer near pH 5 and a molecule that holds iron and aluminium faster than fluoride does. You know this trick from Chapter 7.

*The crowd may change.* So the same mixture brings about 1 mol/L of table salt, in the standards and in the sample. This is the cure of @sec:elc-activity.

*The rest of the sample may matter.* Toothpaste has chalk or sand in it, soap and glycerol. A careful laboratory gives a paste without fluoride to its standards, so that all bottles are alike except for one thing.

David Harvey describes such a method, with one gram of paste and plastic cups [@harveyacpotentiometry2026]. Then one draws the voltage against the logarithm of the concentration and reads the sample from the line. You do this on paper in @exr:elc-fluoride.

Is this the total fluoride of the paste? It is the fluoride that went into the water and was free there. Some pastes hold fluoride bound to phosphorus, in sodium monofluorophosphate [@wikipediasmfp2026], and the electrode does not see this part until water has set it free. So a number from an electrode always answers the question "how much is *free*?" Often this is the better question. Whether lime falls out of a water, for example, depends on its free calcium. But you must know which question you have answered.

## One addition in place of a line {#sec:elc-addition}

Sometimes you cannot make standards that are like the sample. Nobody sells river water without calcium. Then the sample itself becomes the standard. You measure it, add a known small amount of the ion, and measure again.

::: example ex:elc-one-addition (Fluoride in tap water, with one addition)
A laboratory has 50.0 mL of tap water and 50.0 mL of the salt mixture in a beaker. The electrode gives 142.0 mV. After 1.00 mL of a solution with 0.0100 mol/L of fluoride it gives 102.5 mV. The slope of this electrode is 58.0 mV. (Invented numbers.)

*The ratio.* Fluoride is a minus ion, so more of it makes the voltage fall. It fell by 39.5 mV. That is a factor of $10^{39.5/58.0} = 4.80$ in the concentration.

*The balance.* Before, the 100 mL held the concentration $c$. After, 101 mL hold $100\,c$ and $1.00 \times 0.0100$, in mmol. So
$$ \frac{100\,c + \qty{0.0100}{}}{101} = \qty{4.80}{}\,c, \qquad c = \frac{\qty{0.0100}{}}{\qty{4.80}{} \times 101 - 100} = \qty{2.60}{} \times 10^{-5}\ \mathrm{mol/L}. $$

*Back to the tap.* The water was thinned to a half. So the tap water has $5.20 \times 10^{-5}$ mol/L, which is 0.99 mg of fluoride in a litre.
:::

::: figure fig:elc-addition {fig=a1-12-one-addition width=0.98}
The voltage before and after the addition of the example, on the line of this electrode. You do not need to know where the line stands. You need its slope, and how far you went.
:::

Look at what you did not need. The zero of the line dropped out, and with it the plug, the crowd and the soap, as long as they are the same before and after. You needed the slope, the volumes and one good standard. The addition must be large enough, or the two voltages lie too close. A factor between two and ten is a good aim. Chapter 11 has the same idea with a straight line.

## Volts for a titration {#sec:elc-silver-volts}

In Chapter 9 a dye showed the end of a titration with silver. A silver wire shows more. @fig:elc-silver-volts has a mixture of iodide and chloride. The solid that dissolves worst comes first: silver iodide. As long as iodide is there, it holds the silver ions down, and the wire sits at a low potential. Then the iodide is gone, and the voltage jumps to the next stair. At the end of the chloride it jumps again.

::: figure fig:elc-silver-volts {fig=a1-12-silver-titration-in-volts width=0.98}
Iodide and chloride, 0.0100 mol/L of each in 50 mL, with silver nitrate of 0.100 mol/L. The voltage of a silver wire against a reference of silver with its chloride. Two jumps give two amounts. Computed, as if no solid took ions of the other kind with it.
:::

One curve, two answers, and no colour. For the end points nobody needs the zero or the slope of this wire. The jumps have their places on the axis of the volume, and the volume is what a burette knows well. In a real beaker the first jump comes a little late, because the first solid carries some chloride down with it. Work with silver nitrate belongs in a laboratory, because it burns the skin and stains it.

::: check chk:elc-which-electrode
@fig:elc-check-which has three samples and the question that goes with each of them.

1. Which electrode would you choose for each one?
2. What is the rival in each sample? Does it count?
3. In which of the samples does the electrode answer another question than the one that was asked?
:::

::: figure fig:elc-check-which {fig=a1-12-check-which-electrode width=1}
For the check. Three samples, and four electrodes on the shelf. Invented numbers.
:::
