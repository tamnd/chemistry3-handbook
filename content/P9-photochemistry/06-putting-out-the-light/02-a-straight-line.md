---
title: A Straight Line
---

We know the shares now. But a detector does not count molecules. It gives a number for the light that reaches it, and this number depends on the lamp, on the lens and on the place of the glass. How do you get rid of all this?

You measure twice and divide.

## One division {#sec:qch-one-division}

Call the reading of the detector $F$, and call it $F_0$ in the glass without a partner. Everything else stays: the same lamp, the same place, the same amount of quinine.

::: derivation der:qch-one-division (From the shares to a straight line) {lean="none: one division of two shares"}
**What we want.** We want to know how the glow $F$ falls when the concentration $[\mathrm{Q}]$ of the partner rises.

**Step 1. The two shares.** Let $k_\mathrm{f}$ be the light and $k_\mathrm{nr}$ all the old losses together. By @eq:jab-shares the share that shines is
$$ \Phi_0 = \frac{k_\mathrm{f}}{k_\mathrm{f} + k_\mathrm{nr}} \quad\text{without a partner,}\qquad \Phi = \frac{k_\mathrm{f}}{k_\mathrm{f} + k_\mathrm{nr} + k_\mathrm{q}[\mathrm{Q}]} \quad\text{with it.} $$

**Step 2. Divide.** The reading is the share times the photons that were taken, times a factor of the apparatus. Both are the same in the two glasses. So
$$ \frac{F_0}{F} = \frac{\Phi_0}{\Phi} = \frac{k_\mathrm{f} + k_\mathrm{nr} + k_\mathrm{q}[\mathrm{Q}]}{k_\mathrm{f} + k_\mathrm{nr}} = 1 + \frac{k_\mathrm{q}[\mathrm{Q}]}{k_\mathrm{f} + k_\mathrm{nr}} . $$

**Step 3. Name the sum.** One divided by $k_\mathrm{f} + k_\mathrm{nr}$ is the lifetime without a partner. We call it $\tau_0$. Then
$$ \frac{F_0}{F} = 1 + k_\mathrm{q}\tau_0[\mathrm{Q}] . $$

**Check.** Without a partner $[\mathrm{Q}]$ is zero, and $F_0/F$ is 1. With so much of it that the new way is as quick as all old ways together, $k_\mathrm{q}[\mathrm{Q}] = 1/\tau_0$, the ratio is 2, and half of the light is left.
:::

The apparatus has gone, and $k_\mathrm{f}$ has gone too. What is left is a straight line.

::: law law:qch-stern-volmer (The law of Stern and Volmer) {lean="none: derived above from the shares of a race"}
When a partner takes the energy of an excited molecule in a meeting, the glow falls so that
$$ \frac{F_0}{F} = 1 + K_\mathrm{SV}[\mathrm{Q}], \qquad K_\mathrm{SV} = k_\mathrm{q}\tau_0 . $$ {#eq:qch-stern-volmer}
This is the **Stern-Volmer law**. It holds when all excited molecules can be reached in the same way, when the partner takes no light of the lamp or of the glow, and when nothing else changes in the glass.
:::

Otto Stern and Max Volmer worked it out in Berlin, and their paper came in 1919 [@wikipediasternvolmer2026]. You will read its title in the notes, for it tells what they were after.

Note which way the fraction stands. It is the *old* glow divided by the *new* one. So the number grows when the light gets weaker. Many readers stumble here once.

::: figure fig:qch-glow-falls {fig=p9-06-glow-falls-line-rises width=1}
The same six glasses in two plots, a model with the numbers of quinine and chloride. Left, the glow that is left falls along a curve that never reaches zero. Right, the old glow divided by the new one rises along a straight line.
:::

Why does anybody turn the plot around? Look at the left side of @fig:qch-glow-falls. You see that the glow falls. But is it *this* curve or a slightly different one? The eye cannot tell one bent curve from another. It is good at one thing only, and that is a straight line. So we choose the axes such that our idea predicts a line. Then each departure can be seen.

::: example ex:qch-table-of-salt (A table for the glass with salt)
*The question.* Quinine has $\tau_0 = 19.3$ ns, and for chloride $k_\mathrm{q}$ is $5.2 \times 10^{9}$ L/(mol s). How much of the glow is left at 2, 5, 10, 20 and 50 mmol/L of chloride? How long do the molecules live?

*Guess first.* At 10 mmol/L we found one half. At five times as much, will a tenth of that be left, or more?

*Work.* The slope is

$$ K_\mathrm{SV} = (\qty{5.2}{} \times 10^{9}\ \mathrm{L/(mol\,s)})(\qty{19.3}{} \times 10^{-9}\ \mathrm{s}) = 100\ \mathrm{L/mol} . $$

At 2 mmol/L the ratio is $1 + 100 \times 0.002 = 1.2$, and $1/1.2 = 0.83$ of the glow is left. The lifetime falls by the same ratio, as you saw in @ex:qch-with-salt.

| Chloride, mmol/L | $F_0/F$ | glow that is left | lifetime, ns |
| ---: | ---: | ---: | ---: |
| 0 | 1.0 | 100 % | 19.3 |
| 2 | 1.2 | 83 % | 16.1 |
| 5 | 1.5 | 67 % | 12.9 |
| 10 | 2.0 | 50 % | 9.6 |
| 20 | 3.0 | 33 % | 6.4 |
| 50 | 6.0 | 17 % | 3.2 |

*Look back.* Five times as much salt as for one half leaves a sixth, not a tenth. Each further portion of salt has less light to take away.
:::

One number describes the whole table. When $K_\mathrm{SV}$ is 100 L/mol, half of the glow is left at $1/K_\mathrm{SV} = 0.010$ mol/L. *The concentration that takes one half is one divided by the slope.*

## Thirteen points from an open archive {#sec:qch-thirteen-points}

The table was computed, so the line is perfect. How does it look when somebody has measured?

In the last chapter you met acetone vapour in light of many colours, with helium in it (@sec:qyd-what-was-measured). There the event was no glow. It was a molecule that breaks. But an excited molecule of acetone that meets a helium atom can lose its energy before it breaks. This is one more way out, and the arithmetic is the same. Only the event has another name.

The archive gives, for each amount of helium, how many times better the light of 248 nm was than the light of the other colour [@link2025]. This number is one divided by a yield. So it must rise along a straight line, just as $F_0/F$ does.

::: figure fig:qch-line-of-acetone {fig=p9-06-line-of-acetone width=1 interactive=line-of-acetone}
Acetone at 302 nm and 295 K, thirteen measured points with their doubts [@link2025]. The line is our own fit. It does not start at 1, for nobody divided by the value without helium. On the web page you move the line and read how well it fits.
:::

There is a small difference. We have no point without any helium, so we do not know the value at zero. We cannot divide by it. But the line tells us. Where it meets the axis on the left, there is no helium.

::: example ex:qch-acetone-line (A slope with its doubt)
*The question.* The best line through the thirteen points has the height $0.3458 \pm 0.0066$ at zero and the slope $0.0814 \pm 0.0024$ for each $10^{18}$ helium atoms in a cubic centimetre. How large is $K_\mathrm{SV}$ in L/mol, and how much helium takes one half of the yield?

*Guess first.* At the right end, with $8 \times 10^{18}$ atoms, the value is about three times as high as at zero. So one half should be lost near $4 \times 10^{18}$.

*Work.* Divide the whole line by its height at zero. Then it begins at 1, and its slope is $K_\mathrm{SV}$:

$$ K_\mathrm{SV} = \frac{\qty{0.0814}{} \times 10^{-18}\ \mathrm{cm^3}}{\qty{0.3458}{}} = \qty{2.35}{} \times 10^{-19}\ \mathrm{cm^3}\ \text{for one atom.} $$

A mole has $6.022 \times 10^{23}$ atoms, and a litre has 1000 cm³. So

$$ K_\mathrm{SV} = \frac{(\qty{2.35}{} \times 10^{-19})(\qty{6.022}{} \times 10^{23})}{1000}\ \mathrm{L/mol} = 142\ \mathrm{L/mol} . $$

One half is lost at $1/K_\mathrm{SV} = 7.0$ mmol/L. At 295 K this is a pressure of $(7.0\ \mathrm{mol/m^3})(8.314\ \mathrm{J/(mol\,K)})(295\ \mathrm{K}) = 1.7 \times 10^{4}$ Pa, or 0.17 bar.

*Look back.* 7.0 mmol/L is $4.2 \times 10^{18}$ atoms in a cubic centimetre, as we guessed.
:::

How sure is the 142? Here one can fool oneself. The slope has a doubt of 2.9 percent and the height one of 1.9 percent. Put together as if they knew nothing of each other, they give 3.5 percent, or 5 L/mol. But they do know of each other. A line that starts a bit too high must rise a bit too slowly to hit the same points. (You saw this in @sec:fit-constant-error.) Then the two errors do not cancel in the ratio, they add up, and the doubt becomes 6 L/mol.

And there is more. Look at the points at 1.7 and 4.2 in @fig:qch-line-of-acetone. They lie about three of their own error bars from the line. Over all points the scatter is about 1.6 times as large as the error bars allow. Whoever takes this seriously writes $142 \pm 10$ L/mol. We do.

## Reading the two ends {#sec:qch-two-ends}

::: figure fig:qch-what-the-ends-mean {fig=p9-06-what-the-ends-mean width=1}
What a line of this kind tells. The height at zero is the value that a molecule has when nobody disturbs it. The slope divided by this height is $K_\mathrm{SV}$. Where the line has reached twice its first height, one half is lost. A sketch.
:::

@fig:qch-what-the-ends-mean holds for each line of this kind, whatever stands on the upright axis. *The left end tells about the molecule by itself. The slope tells about the partner.* This is why chemists add helium and then go back to none. They want the left end, and they cannot measure there, for too few molecules would be seen or the gas would behave badly. So they walk up to the wall in steps and draw the last piece.

What does another colour do to the line?

::: figure fig:qch-four-colours {fig=p9-06-line-at-four-colours width=1}
The points for four colours of light, each with its own best line [@link2025]. At 302 and 305.5 nm helium is an equally good thief, with $K_\mathrm{SV}$ of 142 and 140 L/mol. At 308 and 310.5 nm it is better, with 242 and 230 L/mol.
:::

A photon of longer wavelength brings less energy. Then the molecule stays longer before it breaks, and helium has more time. This fits @law:qch-stern-volmer, for the slope holds $\tau_0$. But it does not *prove* it, because the slope holds $k_\mathrm{q}$ too. We come back to this in the next section.

## When there is no line {#sec:qch-no-line}

Now the test that gives the plot its worth. The same archive, the same work, 320 and 325 nm.

::: figure fig:qch-where-it-bends {fig=p9-06-where-the-line-bends width=1}
The points for 320 and 325 nm with the best straight line [@link2025]. The first points lie below the line, the next ones above it, and the last ones below it again. There is no line in these data.
:::

A computer gives you a best line for these points too. It even gives a doubt. But look at how the points lie. At 320 nm the first six lie below the line, then eleven lie above it, and the last three are below again. This is no scatter. Scatter has no order. *The points say that they do not want to be a line.*

The number that measures it is the sum of the squares, each distance divided by its own doubt, for each degree of freedom (@sec:fit-line-or-none). For a line that fits it is near 1. For 302 nm it is 2.5, and for 320 nm it is 10.3. And look again at 308 nm in @fig:qch-four-colours. There it is 16.8, and the first point lies far below its line. So 308 nm is not a clean line either, although it looks good from a distance.

What does it mean when a line bends *down*, so that more helium helps less and less? One of the conditions of the law must be broken. Not all excited molecules can be reached in the same way. Perhaps there are two kinds of them, a slow one that helium catches easily and a quick one that it hardly ever catches. The points do not say who the two are. We do not say it either.

What should you do with such data? Do not force a line on them and print the slope. Say that they bend, show them, and look for the reason.

::: check chk:qch-read-the-slope
@fig:qch-check-slope shows the glow of an invented dye with a partner.

1. How large is $K_\mathrm{SV}$?
2. At which concentration is half of the glow left?
3. Which share of the glow is left at 12 mmol/L?
4. A student draws $F/F_0$ and not $F_0/F$, and tries a straight line. What will the student see?
:::

::: figure fig:qch-check-slope {fig=p9-06-check-read-the-slope width=0.9}
For @chk:qch-read-the-slope. The points are invented.
:::
