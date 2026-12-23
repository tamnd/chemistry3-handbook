---
title: How much it takes
---

Two buffers can have the same pH, and one of them gives up after a few drops. @fig:buf-duel-curves follows three beakers of 100 mL while strong acid goes in, millimole by millimole.

::: figure fig:buf-duel-curves {fig=p2-09-duel-curves width=1 interactive=buffer-duel-curves}
Computed curves for 100 mL of water, of a buffer with 1 mmol of each partner, and of one with 10 mmol of each. The dots mark the place where the acid that came in is as much as the base that was there.
:::

Follow the solid line. For eight millimoles it leans down gently, from 4.76 to 3.81, less than one step. Then it breaks. From 8 to 11 mmol it falls by almost two steps, and after that the beaker behaves like water. At 11 mmol its pH is 2.03, and water with 1 mmol has 2.00. Ten of the eleven were taken in, and the eleventh found nobody at home.

The dashed line has the same shape, ten times narrower. So here is the first answer, and it needs no equation. A buffer takes as many millimoles of strong acid as it has of the base partner, and as many millimoles of strong base as it has of the acid. The ratio says where the pH sits. The amounts say how long it sits there.

## A number for the resistance {#sec:buf-capacity-number}

The break is easy to see. But long before it, the solid line is flat at some places and steeper at others. For a plan we need a number for "flat". Which one?

Ask how much strong base one litre needs to move up by one step of pH. If the answer is a large number, the liquid resists well. The slope of the line changes on the way, so we take a tiny portion of base and divide by the tiny change that it makes.

::: definition def:buf-capacity (Buffer capacity) {lean="none: a definition, with nothing to prove"}
The **buffer capacity** $\beta$ of a solution is the strong base that goes into one litre, divided by the rise of the pH, for a small portion:
$$ \beta = \frac{\mathrm{d}c_\mathrm{b}}{\mathrm{d}\,\mathrm{pH}}. $$ {#eq:buf-beta}
Here $c_\mathrm{b}$ is the strong base that was added, in mol/L. A strong acid counts as a negative portion of base.
:::

@fig:buf-capacity-as-slope shows it on a curve. $\beta$ is large where the line is flat, because a flat line needs much base for one step.

::: figure fig:buf-capacity-as-slope {fig=p2-09-capacity-as-slope width=0.85}
The pH of a buffer with 0.20 mol/L of both partners together, while strong acid (left) or strong base (right) goes in. The two straight lines touch the curve. The steeper one belongs to the smaller capacity.
:::

Where is the line flattest? Many people guess that the best buffer has much more base than acid, at least against an acid. Guess before you read on. The balance of the charges decides it.

::: derivation der:buf-capacity (The capacity of a buffer)
Take a buffer with $c$ mol/L of both partners together, and let it hold $c_\mathrm{b}$ mol/L of sodium ions. Some came with the salt, and some come with the sodium hydroxide that we add.

1. *The solution has no charge.* As in Chapter 8, $c_\mathrm{b} + h = K_\mathrm{w}/h + [\ce{A-}]$.
2. *How much is $[\ce{A-}]$?* The share of the base form is $K_\mathrm{a}/(K_\mathrm{a} + h)$, so
$$ c_\mathrm{b} = \frac{c\,K_\mathrm{a}}{K_\mathrm{a} + h} - h + \frac{K_\mathrm{w}}{h}. $$ {#eq:buf-charge}
3. *How does this change with $h$?* Differentiate term by term:
$$ \frac{\mathrm{d}c_\mathrm{b}}{\mathrm{d}h} = -\frac{c\,K_\mathrm{a}}{(K_\mathrm{a}+h)^2} - 1 - \frac{K_\mathrm{w}}{h^2}. $$
4. *We want the pH and not $h$.* Since $h = 10^{-\mathrm{pH}}$, one has $\mathrm{d}h/\mathrm{d}\,\mathrm{pH} = -h\ln 10$. Multiply the two:
$$ \beta = \ln 10\left(\frac{c\,K_\mathrm{a}\,h}{(K_\mathrm{a}+h)^2} + h + \frac{K_\mathrm{w}}{h}\right). $$ {#eq:buf-capacity}
:::

Three terms, and each has a meaning. The first belongs to the buffer. It is proportional to $c$, so twice the amount resists twice as well. The other two are there even in water, and they matter only at the two ends of the scale.

Now the best place. The first term is largest where $K_\mathrm{a}h/(K_\mathrm{a}+h)^2$ is largest. A square is never negative, so $(K_\mathrm{a}-h)^2 \ge 0$. Add $4K_\mathrm{a}h$ to both sides, and you have $(K_\mathrm{a}+h)^2 \ge 4K_\mathrm{a}h$. So the fraction is never more than $\frac{1}{4}$, and it is $\frac{1}{4}$ only if $h = K_\mathrm{a}$. In words, the best place is where the pH is the $\mathrm{p}K_\mathrm{a}$ and the two partners are equal. There

$$ \beta \approx \frac{\ln 10}{4}\,c = \qty{0.576}{}\,c. $$ {#eq:buf-best}

::: lean der:buf-capacity
**A computer checked this.** Lean checked that the slope of @eq:buf-charge against the pH is @eq:buf-capacity, at every pH. It also checked that the buffer term has its highest point at $h = K_\mathrm{a}$ and only there. This is true for each weak acid. The balance of the charges and the two constants went in as they are, so the result is good for a dilute solution.
:::

Why is a crowd of base not better? A small portion of acid does move less base, compared to the base that is there. But it finds so little of the acid partner that this one grows by a large factor. The pH hears both. @fig:buf-capacity-curve shows the hill.

::: figure fig:buf-capacity-curve {fig=p2-09-capacity-curve width=1 interactive=capacity-curve}
The capacity of two ethanoate buffers against the pH, from @eq:buf-capacity. The labels give both partners together. The dashed line is water.
:::

One step away from the top of the hill a third is left, and two steps away 4 percent. That is the reason for the rule of the last section that a buffer works about one step to each side. And look at the walls. At pH 1 a solution already holds \qty{0.1}{mol/L} of $\ce{H3O+}$, and a little more changes nothing. So strong acids and strong bases resist too, in their own way. In the middle water has no resistance at all. At pH 7 its $\beta$ is \qty{0.0000005}{mol/L}, and this is why the pH of pure water is so hard to measure. A trace of anything moves it.

::: example ex:buf-capacity (How much buffer do I need?)
*Known case first.* The mixture of @sec:both-partners has $c = \qty{0.20}{mol/L}$, half and half. So $\beta = 0.576 \times 0.20 = \qty{0.115}{mol/L}$. The added \qty{1.0}{mmol} in 100 mL is \qty{0.010}{mol/L}, and the pH moves by $0.010/0.115 = 0.087$. The ratio gave 0.09.

*Now a plan.* A reaction in 250 mL sets \qty{2.0}{mmol} of acid free, and the pH may move by 0.10 at most. How strong must the buffer be? The acid is $2.0/250 = \qty{0.0080}{mol/L}$. So $\beta$ must be $0.0080/0.10 = \qty{0.080}{mol/L}$, and at the best place $c = 0.080/0.576 = \qty{0.14}{mol/L}$. That is \qty{35}{mmol} in the 250 mL, or 17.5 of each.

*Test with the ratio.* $\log_{10}\frac{17.5 - 2.0}{17.5 + 2.0} = \log_{10}\frac{15.5}{19.5} = -0.10$.
:::

What would another strength have done? @fig:buf-plan-strength answers with the ratio. A third of the strength lets the pH fall three times as far. And more than \qty{0.14}{mol/L} buys less and less.

::: figure fig:buf-plan-strength {fig=p2-09-plan-strength width=0.95}
How far 2.0 mmol of strong acid takes the pH of 250 mL down, for a buffer with equal parts and $c$ mol/L of both partners together. Computed from the ratio.
:::

The capacity is a slope, so use it for small changes only. For large ones go back to the millimoles and the ratio. How much acid takes an equal mixture down one whole step? Then the ratio must be 1 to 10. Of 22 parts, half and half is 11 and 11, and in the end it is 2 and 20. So 9 of the 11 parts of the base are gone. When the pH has moved by one step, four fifths of the buffer are used up, and the break is near (@fig:buf-one-step-down).

::: figure fig:buf-one-step-down {fig=p2-09-one-step-down width=1}
One step of pH in 22 particles. The first third of the step turns four ions of the base into the acid, and the other two thirds turn only five. The particles that have changed have a coloured edge.
:::

::: simulation sim:buf-titrate (The break in your own beaker) {sim=titrate}
The program lets an acid or a base run into a beaker, and it writes the pH and the capacity on the way. The solid line of @fig:buf-duel-curves is `-acid ethanoic:0.20:0:4.76 -strong 0.10 -volume 100 -base -1 -to 12`. Here `-strong` is the sodium that came with the salt, and each millilitre from the burette brings one millimole of strong acid.

- Let the program start with more base than acid, with `-strong 0.15`. Guess first: does the break come sooner or later? Is the capacity at the start larger or smaller?
- Take ten times less of both partners, with `-acid ethanoic:0.02:0:4.76 -strong 0.01`. What happens to the pH at the start, and what to the break?
- Take another pair with the same amounts, `-acid boric:0.20:0:9.24`. The start moves. Does the break move too?
:::

::: check chk:how-much
1. Buffer P has \qty{5}{mmol} of each partner in 50 mL. Buffer Q has \qty{5}{mmol} of each in 500 mL. Each gets \qty{1}{mmol} of strong acid. Which pH moves more? And which one has the larger $\beta$?
2. A beaker holds \qty{8}{mmol} of $\ce{HA}$ and \qty{2}{mmol} of $\ce{A-}$. How much strong base can it take before it breaks, and how much strong acid?
3. What is $\beta$ for \qty{0.30}{mol/L} of both partners together at the best place? And one step away from it?
4. Hydrochloric acid with \qty{0.10}{mol/L} has pH 1.0 and a large $\beta$. Is it a buffer?
:::

We have let acid fall into a buffer and watched the pH. A chemist does it the other way round. She lets a base fall into an acid, she does not know how much acid there is, and the break in the curve tells her. Where have you met this break before?
