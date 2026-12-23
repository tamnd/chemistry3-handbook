---
title: Products and quotients
---

A sheet of kitchen foil is 30.0 cm long and 30.0 cm wide, so its area is 900 cm². Now you learn that the length is 1 percent more than you thought, and the width 2 percent more. How much more is the area?

@fig:prp-area shows it. One strip is added at the side and one at the top. The strips have 1 and 2 percent of the area. There is also a small corner where both come together, and it has 1 percent of 2 percent: 0.02 percent. Together the area grows by 3.02 percent. If you leave out the corner, you say 3 percent, and nobody will complain.

::: figure fig:prp-area {fig=f3-06-area width=0.9}
A sheet that is 1 percent longer and 2 percent wider. The strips are drawn ten times too wide, or you would not see them. The small dark corner is what we leave out.
:::

So in a product the *relative* changes add. This is the whole secret of the percent in Chapter 5.

## Percent add like grams {#sec:prp-relative}

::: derivation der:prp-product (Relative errors in products and quotients) {lean="none: an approximation for small a and b; the exact terms are written out"}
1. Let the inputs be off by the fractions $a$ and $b$. Then the product is
$$ x(1 + a) \cdot y(1 + b) = xy\,(1 + a + b + ab). $$ {#eq:prp-product}
2. If $a$ and $b$ are 0.01 and 0.02, then $ab$ is 0.0002. Leave it out. The product is off by the fraction $a + b$.
3. For a quotient we need $1/(1 + b)$. Multiply out $(1 - b)(1 + b) = 1 - b^2$. For $b = 0.02$ this is 0.9996, nearly 1. So $1/(1 + b)$ is nearly $1 - b$, and the quotient is off by the fraction $a - b$.
4. Now $a$ and $b$ are errors that add or subtract, and that is the case of @law:prp-squares. With separate causes their squares add, and the sign does not matter.
:::

With $u(x)/x$ for the relative uncertainty, a product and a quotient have the same rule:
$$ \left(\frac{u(z)}{z}\right)^2 = \left(\frac{u(x)}{x}\right)^2 + \left(\frac{u(y)}{y}\right)^2 \quad\text{for}\quad z = xy \ \text{ and }\ z = \frac{x}{y}. $$ {#eq:prp-relative}

A pure number such as 2 or $\pi$ has no doubt, so it changes nothing in percent.

This is all you need to do most budgets in your head. A mass is good to 0.1 percent and a volume to 1 percent. How good is the density? The squares are 0.01 and 1, so the total is 1.005 percent. You need no calculator to say "one percent", and you know at once which tool to blame (@fig:prp-density-in-the-head).

::: figure fig:prp-density-in-the-head {fig=f3-06-density-in-the-head width=0.85}
Three densities. The bars are the mass, the volume and the result, in percent. Only where the two inputs are of one size do you have to calculate.
:::

## The same doubt three times {#sec:prp-powers}

Now to the ball from the beginning. Its volume is $\frac{\pi}{6}d^3$, and $d$ is good to 1 percent. The formula multiplies $d$ by $d$ by $d$. Three lines of 1 percent, and their squares add to $\sqrt{3} = 1.7$ percent?

Think about what happens in the real ball. It is a little wider than you believe, by 1 percent. Then it is longer by 1 percent, wider by 1 percent and higher by 1 percent, all three at the same time. There is no luck in it that could cancel anything, because there is only one $d$. The three factors do not have three errors. They have one error, three times.

::: derivation der:prp-power (The rule for powers) {lean="none: the case b = a of der:prp-product, used again and again"}
1. If $d$ is off by the fraction $a$, then $d \cdot d$ is off by $a + a = 2a$, by @eq:prp-product. The next factor makes it $3a$.
2. So $d^n$ is off by $n$ times the fraction $a$. This holds for each error that $d$ could have, so it holds for the typical one:
$$ \frac{u(d^n)}{d^n} = |n|\,\frac{u(d)}{d}. $$ {#eq:prp-power}
3. Read it backwards for a root. If $y = \sqrt{x}$, then $x = y^2$ has twice the percent of $y$. So the root has half the percent of $x$.
4. For $1/d$ the power is $-1$, and the result is off by $-a$, by step 3 of @der:prp-product. The error changes its direction and keeps its size. So $|n|$ in the rule is $n$ without its sign.
:::

::: example ex:prp-ball (A steel ball)
A ball has a diameter of $30.0 \pm 0.3$ mm and a mass of 110.3 g. What is its density?

*The volume.* $V = \frac{\pi}{6}(\qty{3.00}{cm})^3 = \qty{14.14}{cm^3}$.

*The percent.* The diameter has 1 percent, so the volume has $3 \times 1 = 3$ percent. The mass has almost nothing.

*The test.* With 30.3 mm the volume is 14.57 cm³, and that is 3.03 percent more. The rule is right, and the 0.03 percent are the corners that it leaves out.

The density is $7.80 \pm 0.23$ g/cm³.
:::

So the third answer was right: 3 percent. @fig:prp-ball-layers shows where they sit. A skin of 0.15 mm all around the ball looks like nothing, and it has 3 percent of the steel.

::: figure fig:prp-ball-layers {fig=f3-06-ball-layers width=0.9}
A ball that is wider by a small part. (a) The skin is 0.15 mm thick at a radius of 15 mm. (b) The same skin, spread out flat: the area of the ball times the thickness. It has 3 percent of the volume.
:::

Whoever measures the diameter of a ball should do it well. The guide for such work is short: spend your time on the input with the highest power. @fig:prp-powers has some of them side by side.

::: figure fig:prp-powers {fig=f3-06-powers width=0.9}
What becomes of 1 percent. A square doubles it, a third power makes it three times as large, and a root halves it. The power $-1$ leaves the size as it is, only the direction turns.
:::

Do you remember the oil drops of Millikan? The charge depends on the viscosity of the air with the power 3/2 (@sec:bud-five-viscosities). So an error of 0.41 percent in the viscosity became 0.61 percent in the charge.

## Which money? {#sec:prp-two-moneys}

There are two rules now, and they use two kinds of money. You pay a sum in grams, and a product in percent. Most formulas have both. Then go through the formula in the order in which you calculate, and change the money at each step where you need to (@fig:prp-two-moneys).

::: figure fig:prp-two-moneys {fig=f3-06-two-moneys width=1}
The density of the water in the jug, step by step. The difference is computed with grams, the quotient with percent. Between them the money is changed: the grams are divided by the mass of the water.
:::

::: example ex:prp-order (First the difference, then the quotient)
A jug has 142 g, and with water up to its mark 649 g. Each display has $u = 0.29$ g. The mark is at 500 mL with $u = 7.3$ mL, for the mark and the eye together (@lab:bud-density). What is the density? We leave out the push of the air, which is only 0.1 percent.

*The difference, in grams.* $m = 507$ g with $u(m) = \sqrt{0.29^2 + 0.29^2} = 0.41$ g.

*Change the money.* $0.41/507 = 0.08$ percent, and $7.3/500 = 1.46$ percent.

*The quotient, in percent.* $\sqrt{0.08^2 + 1.46^2} = 1.46$ percent.

*Back again.* $\rho = 507/500 = 1.014$ g/mL, and 1.46 percent of this is 0.015 g/mL.
:::

What happens if somebody takes the wrong money? With percent in the difference, the jug would have $0.29/142 = 0.20$ percent and the full jug 0.04 percent. Together that is 0.21 percent of 507 g, or 1.06 g, more than twice the right 0.41 g. In another case it would be far too small. In the opening of this chapter, percent would give 0.02 in place of 4.6.

There is one trap in this step-by-step way. It works only if each input appears *once*. In $\frac{x}{x + y}$ the letter $x$ stands above and below the line, and if $x$ is too large, both are too large. Then the steps share a cause, and the squares are wrong. The next section has a method that does not fall into this trap.

::: check chk:products-and-quotients
1. A concentration is computed from a mass (0.3 percent) and a volume (0.4 percent). How good is it?
2. The area of a round filter is found from its diameter, which is known to 2 percent. How good is the area? And the diameter, if you had measured the area to 2 percent?
3. The time that a stone needs to fall 1 m goes as the square root of the height. You know the height to 1 percent. How good is the computed time?
4. In $\frac{a - b}{c}$ you know all three to 1 percent. $a$ is 10, $b$ is 9 and $c$ is 50. Which input decides the result?
:::
