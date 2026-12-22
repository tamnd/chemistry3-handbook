---
title: Compute the mixture
---

$K$ tells you one thing about the end of a reaction. What you put into the flask tells you another. Together they are enough: you can compute how much of everything is there when the mixture has settled. This section does it four times, with a square root, with a quadratic equation, by trial, and with a shortcut that you have to check.

## A table with one unknown {#sec:far-one-unknown}

A laboratory heats hydrogen and iodine in a closed bulb to 700 K. Both are gases there, and they form hydrogen iodide:
$$ \ce{H2(g) + I2(g) <=> 2HI(g)}, \qquad K = 55. $$ {#eq:far-iodide}
The value belongs to 700 K, and Chapter 7 gets it from two measured rates [@hinshelwood1929]. The bulb starts with one mole of hydrogen and one mole of iodine. What is in it at the end?

There seem to be three unknown amounts. But they are tied together. Let $x$ moles of hydrogen react. Then $x$ moles of iodine react too, and $2x$ moles of $\ce{HI}$ form. This $x$ is the extent $\xi$ of Chapter 1. Write it down in three rows:

| Amount, mol | $\ce{H2}$ | $\ce{I2}$ | $\ce{HI}$ |
|:-----------|------:|------:|------:|
| Start | 1 | 1 | 0 |
| Change | $-x$ | $-x$ | $+2x$ |
| End | $1 - x$ | $1 - x$ | $2x$ |

In English the rows are often called *initial*, *change* and *equilibrium*, so this is an [ICE table]{.idx}. The middle row always follows the coefficients. The last row is the sum of the two above it, and it has one unknown.

::: derivation der:far-ice-table (The end from the start)
The end must have the quotient $K$. The bulb has the volume $V$, and each concentration is an amount divided by $V$. There are two factors above and two below, so $V$ cancels, and we can put in the amounts:
$$ \frac{(2x)^2}{(1 - x)(1 - x)} = 55. $$
Both sides are squares. Take the root. All amounts are positive, so we need the positive one:
$$ \frac{2x}{1 - x} = \sqrt{55} = \qty{7.416}{}, \qquad x = \frac{\qty{7.416}{}}{2 + \qty{7.416}{}} = \qty{0.788}{}. $$
:::

::: lean der:far-ice-table
**A computer checked this.** Lean took any constant $K$ above zero and any equal amounts $a$ of the two gases. Then $x = a\sqrt{K}/(2 + \sqrt{K})$, and no other $x$ between 0 and $a$ fits. It also checked that a reaction has at most one end for each start, whatever its equation is. Further on in this section comes @eq:far-alpha for the brown gas. Lean checked it too, and that more pressure splits a smaller part. Lean took the gases as ideal.
:::

So the bulb ends with 0.212 mol of hydrogen, 0.212 mol of iodine and 1.575 mol of hydrogen iodide. Put the numbers back to check them: $1.575^2/0.212^2 = 55$. This last step takes ten seconds, and it finds most mistakes.

Now start from the other side, with 2 mol of $\ce{HI}$ and nothing else. The atoms are the same as before. If $y$ moles of hydrogen form, the last row is $y$, $y$ and $2 - 2y$, and $(2 - 2y)^2/y^2 = 55$ gives $y = 0.212$. The bulb ends as the first one did. @fig:far-ice-table-bars shows both, and a third bulb.

::: figure fig:far-ice-table-bars {fig=p2-05-ice-table-bars width=1}
Three bulbs at 700 K, amounts in moles. The dashed bars are the start and the full bars the end. The first two bulbs hold the same atoms, and they end alike.
:::

## When the root does not help {#sec:far-quadratic}

The third bulb gets one mole of hydrogen and two moles of iodine. The end has $1 - x$, $2 - x$ and $2x$, and
$$ \frac{(2x)^2}{(1 - x)(2 - x)} = 55. $$ {#eq:far-odd-bulb}
The lower part is no square now. Multiply by it and collect: $51x^2 - 165x + 110 = 0$. The formula for a quadratic equation gives two answers,
$$ x = \frac{165 \pm \sqrt{165^2 - 4 \times 51 \times 110}}{2 \times 51} = \frac{165 \pm \qty{69.17}{}}{102}, $$
which are 0.939 and 2.30. Which one is the bulb? With $x = 2.30$ there would be $1 - 2.30 = -1.30$ mol of hydrogen. No bulb holds less than nothing, so $x = 0.939$.

The hydrogen is now used up to 94 percent. With equal amounts it was 79 percent. The extra iodine did that, although it stays in the bulb nearly unused. This is a common trick. If one of the substances is dear and the other cheap, take more of the cheap one.

Will there always be one good answer and never two? @fig:far-root-finding shows why. Let $x$ grow from 0 to 1, as far as the hydrogen lasts. Above the line of the fraction the $\ce{HI}$ grows, below it the elements get less, so the quotient can only grow. It begins at zero. When the hydrogen runs out, it goes over all limits. On the way it must pass 55, and it does so once. So the amounts at the start and $K$ fix the end. That is why it does not matter how you get there.

::: figure fig:far-root-finding {fig=p2-05-root-finding width=0.8}
The quotient @eq:far-odd-bulb on its way from $x = 0$ to $x = 1$. The scale on the left goes up by factors of ten. The curve crosses the dashed level of $K$ once.
:::

## Halve and look {#sec:far-halving}

For most reactions the equation for $x$ is worse than a quadratic, and there is no handy formula. You do not need one. You know that the quotient grows with $x$. So guess the middle, compute $Q_\mathrm{r}$, and see if it is too small or too large. Then you know in which half the answer lies. Take the middle of that half, and go on. This is the [halving method]{.idx}.

In @fig:far-halving the first guess is $x = 0.5$. There $Q_\mathrm{r} = 1/(0.5 \times 1.5) = 1.3$. That is too small, so the answer lies above. The next guess is 0.75, and so on. After six guesses the answer is between 0.9375 and 0.9531. Each step halves the doubt. Ten steps make it a thousand times smaller, and a calculator with a memory does them in some minutes. A computer does fifty steps before you can blink, and it needs no other method for any reaction of this chapter.

::: figure fig:far-halving {fig=p2-05-halving width=1}
The halving method for @eq:far-odd-bulb. Each bar is what is left after the last step, and the short line is the next guess. On the right is the quotient there, to compare with 55.
:::

## The part that is split {#sec:far-part-split}

For the brown gas one asks another question: what part of the $\ce{N2O4}$ is split? This part is called the [degree of dissociation]{.idx} $\alpha$. It is 0 when all pairs are whole and 1 when none is left. A gauge on the tube shows the total pressure $p$, so let us find $\alpha$ from $K$ and $p$.

::: derivation der:far-alpha (The split part and the pressure)
Before the splitting there is one mole of $\ce{N2O4}$. The part $\alpha$ splits, so there are now $1 - \alpha$ moles of $\ce{N2O4}$ and $2\alpha$ moles of $\ce{NO2}$, together $1 + \alpha$. Each gas has its share of the total pressure. We count $p$ in bar:
$$ p(\ce{N2O4}) = \frac{1 - \alpha}{1 + \alpha}\,p, \qquad p(\ce{NO2}) = \frac{2\alpha}{1 + \alpha}\,p. $$
Put them into $K = p(\ce{NO2})^2/p(\ce{N2O4})$. One factor $1 + \alpha$ cancels, and $(1 + \alpha)(1 - \alpha) = 1 - \alpha^2$:
$$ K = \frac{4\alpha^2}{1 - \alpha^2}\,p, \qquad\text{so}\qquad \alpha = \sqrt{\frac{K}{K + 4p}}. $$ {#eq:far-alpha}
:::

At 25 °C and 1 bar $\alpha = \sqrt{0.148/4.148} = 0.189$. That is the tube of the first pages, with 3 pairs of 16 split. At 0.1 bar it is 0.52, and at 10 bar 0.061. When the gas has more room, more of it is split. @fig:far-alpha-against-pressure shows it for two temperatures, and at the higher one there are measurements to compare.

::: figure fig:far-alpha-against-pressure {fig=p2-05-alpha-against-pressure width=0.8}
The split part of $\ce{N2O4}$, computed with $K = 0.148$ at 25 °C and $K = 0.88$ at 49.7 °C. The dots are the measurements of the brothers Natanson at 49.7 °C [@nernst1904, p. 440]. The value 0.88 is the mean of these five, so one number fits five points.
:::

## A shortcut, and its check {#sec:far-shortcut}

In Chapter 1 there was a box with a thousand molecules of acetic acid, also called ethanoic acid, and 13 of them were split. Now you can get this number. The acid splits in water by
$$ \ce{CH3COOH(aq) <=> CH3COO-(aq) + H+(aq)}, \qquad K = \qty{1.74e-5}{} $$ {#eq:far-acid}
at 25 °C [@iupac2026]. A litre of weak vinegar has 0.1 mol of it. The last row of the table is $0.1 - x$, $x$ and $x$, so
$$ \frac{x^2}{\qty{0.1}{} - x} = \qty{1.74e-5}{}. $$
$K$ is small, so $x$ will be small. Then $0.1 - x$ is nearly 0.1. Leave the $x$ out there, and the equation is easy: $x^2 = 1.74\times10^{-6}$, so $x = 0.0013$. Of 1000 molecules 13 are split.

You dropped something, so look if you were allowed to. The dropped $x$ is 0.0013, next to 0.1, and that is 1.3 percent. The exact equation gives 0.00131 and the shortcut 0.00132. Good enough.

Now try the same with the brown gas. If $\alpha$ is small, $1 - \alpha^2$ is nearly 1, and @eq:far-alpha becomes $\alpha = \sqrt{K/4p}$. At 1 bar this gives 0.192 in place of 0.189. Fine. At 0.1 bar it gives 0.61 in place of 0.52. Not fine, and the result itself says so: 0.61 is not small. So the check costs nothing. Use the shortcut, look at the result, and if the part that you dropped is more than some percent, go back to the full equation. @fig:far-shortcut-error shows how the two part when the pressure falls.

::: figure fig:far-shortcut-error {fig=p2-05-shortcut-error width=0.8}
The split part of $\ce{N2O4}$ at 25 °C, with the full equation and with the shortcut. Above 1 bar the two lie on each other. Far to the left the shortcut asks for more pairs than there are.
:::

::: simulation sim:far-mixture (Any mixture you like) {sim=mixture}
The program does the halving for you. Give it a reaction, its $K$ and the amounts at the start, and it finds the end, where $Q_\mathrm{r} = K$. Without any change it takes one mole of $\ce{N2O4}$ at 25 °C and 1 bar. Each run also needs `-out` and the name of a folder, where it writes its curves.

- Let the program press harder with `-p 5`, or less with `-p 0.1`. Which way does the mixture go?
- Let it start from the other side with `-start 'NO2=2'`. What is different at the end?
- Let it add a gas that takes no part, with `-start 'N2O4=1,Ar=3'`. Run this once as it is, and once with `-p 0 -v 25`, which keeps the volume. Why do the two answers differ?
:::

::: check chk:compute-the-mixture
1. You start with 1 mol of $\ce{N2}$ and 3 mol of $\ce{H2}$ for $\ce{N2 + 3H2 <=> 2NH3}$. Write the last row of the table, and the total amount.
2. A reaction $\ce{A <=> B}$ has $K = 3$. You start with 1 mol of A. How much B is there at the end? And if you start with 1 mol of B?
3. In the example with 1 mol of hydrogen and 2 mol of iodine, a friend takes the answer $x = 2.30$. How do you show in one line that it is wrong?
4. At 0 °C $K$ of the brown gas is 0.018. Find $\alpha$ at 1 bar, with the shortcut and without.
:::
