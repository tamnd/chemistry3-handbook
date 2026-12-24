---
title: Many roads, one number
---

If all your clocks come from one shop, it does not help to buy another there. The balls had the same trouble. To test them, one needs a road to the same constant on which nobody meets a silicon atom.

There is such a road, and it looks like a joke. It is a balance.

## A balance that knows about light {#sec:con-a-balance}

A weight hangs on a coil of wire, the coil sits in a magnet, and a current goes through the wire. When the current is right, the coil holds the weight. So a mass is compared with electricity. The electrical standards of today rest on effects of the quantum world, and in all of them there is one constant, the Planck constant $h$. At the end of the work the balance says what $h$ is [@andreas2011]. Such a machine is called a [Kibble balance]{.idx}.

But we want $N_\mathrm{A}$, not $h$. Here chemistry gets a present from physics. The *product* $N_\mathrm{A}h$ has been known for a long time, and far better than either of the two. It can be found from other measurements, above all from the colours of the light of hydrogen. In 2015 it was known to 0.7 parts in a thousand million [@azuma2015]. So whoever measures one of the constants has the other for nothing (@fig:con-watt-and-ball).

::: figure fig:con-watt-and-ball {fig=f3-13-watt-and-ball width=1}
Two roads to one pair of constants. The drawing shows only the idea; a real balance of this kind has a room of its own.
:::

The two roads have almost nothing in common: no crystal, no X-rays, no isotopes on the right side, and no coil on the left. Only the kilogram stands behind both, because each of them weighs something. If they meet, that says more than a hundred balls. Did they?

At first they did not. From 1998 on, balls of ordinary silicon and balances were apart by 1.2 parts in a million, far more than their uncertainties allowed. People suspected the molar mass of ordinary silicon [@andreas2011]. This was the reason to pay for a crystal of silicon-28. With it, the gap closed.

## Seven values {#sec:con-seven-values}

We take seven values of $N_\mathrm{A}$ that were known in 2017, three from balls and four from balances. We leave out a ball value of 2011. Its two balls were polished and measured again for the value of 2015 [@azuma2015]. The seven agree in the first six digits, so we write only what comes after 6.02214. In this short form 0.76 means 6.02214076.

::: figure fig:con-seven-values {fig=f3-13-seven-values width=1}
Seven values of the Avogadro constant, each with one standard uncertainty. Blue: from balls. Brown: from balances. The grey band is their mean with votes. Data: [@bartl2017].
:::

You cannot take the plain mean. The value from France has an uncertainty five times as large as that of the two balls of 2017, and it should not have the same say. So each value gets votes, as in the question at the start of this chapter: $w = 1/u^2$. The weighted mean is the sum of all $w\,x$, divided by the sum of all votes $w$. Its uncertainty is one over the root of the votes.

Then comes the test of Chapter 11 (@def:man-birge). For each value, take its distance from the mean and divide by its own uncertainty. If the uncertainties are honest, these numbers are mostly near 1. Square them and add them up; this sum is $\chi^2$. With seven values and one mean, you expect about $7-1 = 6$. The root of what you got over what you expected is the Birge ratio $R_\mathrm{B}$. It says how many times too small the uncertainties look.

::: example ex:con-seven-values (Joining the seven)
We treat the seven values as if they shared nothing. This is not true to the last digit, because the balls share instruments, but it will do for a first look. The values are 0.76(12), 0.84(15), 0.526(70), 1.48(34), 0.953(81), 0.772(55) and 0.52(35). What is their mean, and are the uncertainties honest?

*Votes.* $1/0.12^2 = 69$, and in the same way 44, 204, 9, 152, 331 and 8. Together there are 818 votes.

*Mean.* Multiply each value by its votes, add up, and divide by 818. This gives 0.752.

*Uncertainty.* $1/\sqrt{818} = 0.035$. So the mean is 0.752(35), or 6.022140752(35).

*Test.* The distances from the mean, each in its own uncertainty, are 0.1, 0.6, $-3.2$, 2.1, 2.5, 0.4 and $-0.7$. Their squares add up to $\chi^2 = 22$, where about 6 was expected. The Birge ratio is
$$ R_\mathrm{B} = \sqrt{\frac{22}{6}} = \qty{1.9}{}. $$

*Look back.* The mean is good, but its uncertainty is not. If the seven had been honest, a $\chi^2$ as large as 22 would come about once in a thousand times. Something is not in the budgets.
:::

::: figure fig:con-how-far-off {fig=f3-13-how-far-off width=0.9}
The seven values against their mean. About two of three bars should end inside the grey strip, and nearly all inside $\pm2$. Computed from the data of [@bartl2017].
:::

Here is what we left open at the end of the first section. The balls of 2017 are 3.2 of their uncertainties too low, and the newer balance in the USA is 2.5 too high. Each of them has good reasons for its budget. At least one of the budgets is too small, and these numbers do not say which.

What would you do now? You could throw out the value that is farthest off. It is tempting, and it is wrong. You would remove a careful measurement only because the others disagree with it, and the error might be with the others. The usual way is another one. All seven keep their places, and all uncertainties are made larger by the same factor until $\chi^2$ is about what it should be. The mean does not move. Its uncertainty grows from 0.035 to $1.9\times0.035 = 0.067$. It is a way to say aloud: we do not know what is wrong.

## A net of constants {#sec:con-a-net}

You have seen that $N_\mathrm{A}$ pulled $h$ with it. It did not stop there. The charge of the electron $e$ went with the square root of $h$, the Faraday constant is $N_\mathrm{A}e$, and so on. Until 2019 none of these constants stood by itself. Whoever corrected one had to move the others. Some of them have been fixed since then, but the rest of the net is as tight as before.

::: figure fig:con-net-of-measurements {fig=f3-13-net-of-measurements width=1 interactive=net-of-measurements}
A small net. The balls pull one ring to the left, the balances pull another ring to the left, and the ties do not allow both. So the rings stop between them. Computed from the data of [@bartl2017].
:::

Look at @fig:con-net-of-measurements. The balls want a lower $N_\mathrm{A}$. The balances want a lower $h$, which means a *higher* $N_\mathrm{A}$. The rings can only move together, so they stop where the pulls are in balance. The surer a measurement is, the harder it pulls. This is the weighted mean once more, now for several constants at once.

::: definition def:con-adjustment (Adjustment of constants) {lean="none: a procedure of a task group, not a statement"}
An *adjustment of constants* finds one set of values for many constants at the same time. It takes all good measurements with their uncertainties, and all equations that tie the constants to each other. It chooses the values that make the sum $\chi^2$ of all measurements as small as possible.
:::

A group called CODATA does this every four years. The adjustment of 2022 joined 133 measured numbers. At first $\chi^2$ was 110 where about 54 was expected. So the group did what we did with the seven values. It made some of the uncertainties larger, by factors of 1.7 and 2.5, and then $\chi^2$ was 44 [@mohr2025]. When you copy a constant from a table, you copy one ring of this net. That is also why you should not mix tables: take all your constants from the same year, or the ties do not fit.

## The constant that will not agree {#sec:con-gravity}

Does it always end well? There is one famous constant that hangs in no net. The constant of gravitation, $G$, is tied to no other constant, so nobody can help from the side. All one can do is measure it again. @fig:con-gravity-disagrees shows sixteen such measurements.

::: figure fig:con-gravity-disagrees {fig=f3-13-gravity-disagrees width=1}
Sixteen values of the constant of gravitation in the order of their years. The band is the value of the table with its uncertainty. Data: [@mohr2025, Table XXX].
:::

Many of these bars do not touch each other. The Birge ratio of the sixteen is 3.6. The group made every uncertainty 3.9 times larger, so that even the farthest value is within two of them, and then took the mean: $G$ = \const{G}. After more than two hundred years of work the fourth digit is still open to doubt.

And in which direction have the results moved since 1982? Neither up nor down. The new ones are as far apart as the old ones. So it is not enough to try harder. Something that nobody put into the budgets makes the bars too short. Is it in the instruments, or in us? The next section goes back to the Sun to look for it.

::: check chk:many-roads-one-number
1. A value has the uncertainty 0.05 and another one 0.10. How many times more votes has the first?
2. Five values give $\chi^2 = 4.2$. Are you worried?
3. Suppose that in 2016 somebody had found $h$ higher than thought by 10 parts in a thousand million. What would have happened to $N_\mathrm{A}$?
4. A new ball is measured in the same laboratory, and it agrees with the first one. A new balance agrees with it too. Which of the two makes you surer, and why?
:::
