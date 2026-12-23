---
title: A Ruler that Slides
---

Ten rows of a table gave you one pH. For the next lemonade you begin again. Is there a picture in which all the answers are there already, and you only have to look?

There is one, and you can draw it with a ruler. The trick is to put the logarithm of each concentration on the axis at the side.

## Why logarithms make straight lines {#sec:spc-straight}

Take ethanoic acid, with the total concentration $c_\mathrm{T}$. The concentration of the ion is its share times the total:
$$ [\ce{CH3COO-}] = \frac{K_\mathrm{a}}{h + K_\mathrm{a}}\,c_\mathrm{T} . $$ {#eq:spc-ion-share}

::: derivation der:spc-straight-lines (Two straight lines and a corner)
*Far to the right* of the constant, $h$ is much smaller than $K_\mathrm{a}$, and you may leave it out of the sum. Then $[\ce{CH3COO-}] = c_\mathrm{T}$. This is a level line at the height $\log_{10} c_\mathrm{T}$.

*Far to the left*, $K_\mathrm{a}$ is much smaller than $h$. Then $[\ce{CH3COO-}] = K_\mathrm{a} c_\mathrm{T}/h$, and the logarithm is
$$ \log_{10} [\ce{CH3COO-}] = \log_{10} c_\mathrm{T} + (\mathrm{pH} - \mathrm{p}K_\mathrm{a}) . $$ {#eq:spc-rising-line}
This line goes up by one unit for each unit of pH.

The two lines meet at the point where the pH is $\mathrm{p}K_\mathrm{a}$ and the height is $\log_{10} c_\mathrm{T}$. The true curve cuts this corner a little. At the constant itself, half of the acid is the ion, and $\log_{10} \frac12 = -0.30$. So the curve goes through the point 0.30 below the corner. One unit of pH away from the corner, it is only 0.04 below the straight line.
:::

The whole molecule does the same in the mirror: level on the left, and down by one unit for each unit of pH on the right. An acid with more protons gives more lines, and they can be steeper (@fig:spc-log-lines). The rule is easy to keep: **the slope says how many protons lie between this form and the one that rules here.** At pH 2 the whole citric acid rules. $\mathrm{H_2Cit^-}$ is one proton away and rises with slope 1. $\mathrm{Cit^{3-}}$ is three protons away and rises with slope 3.

::: figure fig:spc-log-lines {fig=a1-04-log-lines width=1}
The four forms of citric acid, 0.050 mol/L in all, with the logarithm of the concentration on the axis at the side. The two grey lines belong to the water. The axis covers a factor of $10^{12}$.
:::

Compare this with the four hills of @fig:spc-citric-shares. There a form with 1 percent lay on the floor. Here it lies two units below the top, and you can still read it.

## One sheet, one strip {#sec:spc-sheet-and-strip}

Two lines are the same for every glass of water in the world:
$$ \log_{10} h = -\mathrm{pH} \qquad \text{and} \qquad \log_{10} [\ce{OH-}] = \mathrm{pH} - 14 . $$ {#eq:spc-water-lines}
They cross at pH 7. Draw them once. This is the *sheet*.

And the lines of the acid? Look at @eq:spc-rising-line again. The constant and the concentration only say where the corner is. The shape is the same for every acid with one proton. So draw the shape once, on a strip that you can see through. This is the *strip*. To change the acid, slide the strip to the left or to the right. To change the concentration, slide it up or down (@fig:spc-sliding-paper).

::: figure fig:spc-sliding-paper {fig=a1-04-sliding-paper width=1}
One strip on one sheet, in three places. A: ethanoic acid, 0.1 mol/L. B: the same acid a hundred times thinner, so the corner goes down by two units. C: the ammonium ion, 0.1 mol/L, with its corner at pH 9.25.
:::

A multiplication has become a push. That is what logarithms are for.

## Read the crossing {#sec:spc-read-crossing}

Now you need the pH, and for this you need the proton balance of @sec:spc-proton-balance. Ethanoic acid in water has $[\ce{H3O+}] = [\ce{CH3COO-}] + [\ce{OH-}]$. Look for the place where the line of $\ce{H3O+}$ meets the higher one of the two others. In @fig:spc-read-the-crossing it meets the ion at pH 2.88. The hydroxide lies there more than eight units lower. It is asleep.

Sodium ethanoate has another balance: $[\ce{H3O+}] + [\ce{CH3COOH}] = [\ce{OH-}]$. So take another crossing on the same drawing. The line of the whole molecule meets the hydroxide at pH 8.88.

::: figure fig:spc-read-the-crossing {fig=a1-04-read-the-crossing width=1}
Two drawings and three crossings. Left, ethanoic acid and its sodium salt, 0.1 mol/L. Right, sodium hydrogencarbonate, 0.1 mol/L, where nothing leaves the glass. Each crossing is one proton balance: pH 2.88 for the acid, 8.88 for its salt and 8.34 for the hydrogencarbonate.
:::

With a middle form it is no harder. Hydrogencarbonate has $[\ce{H3O+}] + [\ce{CO2}] = [\ce{CO3^2-}] + [\ce{OH-}]$ (@ex:spc-soda-alone). The two highest lines are $\ce{CO2}$ and $\ce{CO3^2-}$, and they cross half way between the two corners, at pH 8.34. You can also read how much there is of both: 2 units under the top, so 1 percent each. No formula told you that.

A buffer is read the other way round. You know what you put in, for example ten times as much acid as salt. Then the two lines must stand one unit apart, with the acid on top. That happens one unit to the left of the corner, at pH 3.76.

::: example ex:spc-two-more-crossings (Ammonium chloride and ammonia)
Push the strip to 9.25 and the height $-1$, for 0.1 mol/L.

*Ammonium chloride.* The starting line is $\ce{NH4+}$ and $\ce{H2O}$, so $[\ce{H3O+}] = [\ce{NH3}] + [\ce{OH-}]$. The line of $\ce{NH3}$ is $-1 + \mathrm{pH} - 9.25$, and the line of $\ce{H3O+}$ is $-\mathrm{pH}$. They are equal at $\mathrm{pH} = 10.25/2 = 5.12$.

*Ammonia.* The balance is $[\ce{H3O+}] + [\ce{NH4+}] = [\ce{OH-}]$. The line of $\ce{NH4+}$ is $-1 - (\mathrm{pH} - 9.25)$, and the line of $\ce{OH-}$ is $\mathrm{pH} - 14$. They are equal at $\mathrm{pH} = 22.25/2 = 11.12$.

*Check.* Ten halvings of the whole line give 5.12 and 11.12 as well.
:::

## How far may you trust a ruler? {#sec:spc-trust-the-ruler}

Two things can spoil the reading, and you see both on the paper.

- *The crossing lies near the corner.* There the straight lines are too high, by up to 0.30. Where two slanting lines cross, the pH then moves by about half of the error. Where one of the two is level, it moves by all of it.
- *A third line passes close to the crossing.* Then two terms of the balance count, and not one.

If the crossing is at least one unit away from the corner, and the next line is at least one unit below it, each of the two moves the pH by 0.02, or by 0.04 if one of the crossing lines is level. So the drawing is good to 0.05, and to 0.1 with a level line. Your pencil is hardly better than that. If one of the two is closer, draw the bend, or take the line of @sec:spc-line and halve.

This is the same map as @fig:spc-error-map. The lower border of its green field is the corner: too many molecules are split. The upper border is the hydroxide.

::: check chk:spc-read-a-ph
@fig:spc-check-read-a-ph is the drawing of an acid HA with one proton.

1. What is its constant, and how much of it is there in all?
2. Read the pH of the acid in water, and the pH of its sodium salt.
3. Somebody adds water until everything is ten times thinner. Where are the two crossings now?
4. How much HA is there in the solution of the salt?
:::

::: figure fig:spc-check-read-a-ph {fig=a1-04-check-read-a-ph width=1}
For the check. The lines of an acid HA and its ion, and the two lines of the water.
:::

You have a table for the shares, one line for the pH, and a drawing that shows who is awake. All three rest on the two accounts of @sec:spc-mass, one for the mass and one for the charge. Before you use them on food and on blood, look at two ideas that they do away with.
