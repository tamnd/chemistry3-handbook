---
title: The strange law
---

Why did Bodenstein and Lind look at this reaction at all? Because they thought they knew it. Eight years before, Bodenstein had measured hydrogen with iodine, and it had the simplest law that two gases can have: the rate goes with the hydrogen and with the iodine [@bodenstein1899]. Bromine is the next element above iodine. The equation is the same. So they wanted a second example of the same kind, to compare it with the first. *A completely analogous reaction*, they wrote. It was not. @fig:whl-three-views shows it in three views.

::: figure fig:whl-three-views {fig=p4-10-three-views-chain width=1}
The reaction in three views. In the glass the red-brown colour of bromine fades. In the gas a single atom goes from molecule to molecule. The curve of the product is not the one of a simple law.
:::

This chapter takes the way from the right side of @fig:whl-three-views to the middle: from numbers to a law, and from the law to the atoms.

## What the simple law does wrong {#sec:whl-simple-fails}

Take the numbers of the first series. At the start there are 0.5637 units of hydrogen and 0.2947 units of bromine, and one unit is one mole in 22.42 L. After $t$ minutes at 301.3 °C the part $x$ of each has reacted.

| Time $t$, min | 14.5 | 24.5 | 34.5 | 49.5 | 79.5 | 99.5 | 124.5 | 149.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | 0.0669 | 0.0985 | 0.1262 | 0.1644 | 0.2093 | 0.2306 | 0.2502 | 0.2619 |

With the law of iodine, $r = k[\mathrm{H_2}][\mathrm{Br_2}]$, each point should give the same $k$. In this series $k$ creeps from 0.033 to 0.039. That is not too bad. But in a series with half of both gases it is 0.045 to 0.056, and in one with much bromine 0.024 to 0.026. *A constant that depends on the amount is no constant.* It is too large when there is little bromine. So the law asks too much of the bromine: the true rate falls less than the bromine does. @fig:whl-two-laws puts both halogens beside each other.

::: figure fig:whl-two-laws {fig=p4-10-two-laws-two-tables width=1}
The rate for each unit of hydrogen, against the halogen. Left, iodine: a straight line, twice as much gives twice as much. Right, bromine at the start of eight series: the points bend, and four times as much gives twice as much. The left side is the simple law, not measured points. Right: computed from [@bodenstein1907], Table 5.
:::

## Half an order {#sec:whl-half-order}

Look at the start of a run, where there is no product yet. How does the rate depend on each of the two?

For hydrogen, compare two series that have nearly the same bromine. In one there is 3.6 times as much hydrogen as in the other. The rate for each unit of hydrogen is 0.0087 per minute in both. So the rate goes with the hydrogen to the power one, and nothing is strange here.

::: example ex:whl-initial-square-root (The start against the root of bromine)
From the first reading of eight series you get the rate for each unit of hydrogen. (Each belongs to the middle of the first piece, as in @sec:rat-better-ways.)

| Bromine, unit | 0.136 | 0.222 | 0.246 | 0.261 | 0.417 | 0.482 | 0.614 | 0.764 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1000 \times$ rate for each unit of $\ce{H2}$, 1/min | 6.07 | 7.91 | 8.69 | 8.70 | 10.72 | 11.48 | 13.34 | 14.29 |

*Take the first and the last.* The bromine grows by a factor of $0.764/0.136 = 5.6$. The rate grows by $14.29/6.07 = 2.35$. And $\sqrt{5.6} = 2.37$.

*Take all eight.* The slope of $\ln(\text{rate})$ against $\ln(\text{bromine})$ is the order. It is 0.49.

So the order in bromine is one half at the start. If you draw the same points against the *root* of the bromine, they lie on a line through zero (@fig:whl-root).
:::

::: figure fig:whl-root {fig=p4-10-root-of-bromine width=0.8}
The same eight starts against the square root of the bromine. The line goes through zero, and its slope is 0.0167. Data: [@bodenstein1907], Table 5.
:::

What can half an order mean? A molecule cannot take part as a half. But an *atom* of bromine is half a molecule. If a few molecules are open, $\ce{Br2 <=> 2Br}$, then at equilibrium $[\mathrm{Br}]^2 = K[\mathrm{Br_2}]$, and so $[\mathrm{Br}] = \sqrt{K[\mathrm{Br_2}]}$. A square root in a law whispers: *something has come apart into two.* Bodenstein and Lind heard it. They wrote that the bromine reacts as single atoms, and this half of the riddle was open in 1907 already.

## A brake in the law {#sec:whl-brake-in-law}

Now go on along the series. The law with the root, $r = k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$, is good at the start, and then the reaction falls behind it. Take the slope between two readings and divide it by what this law promises. In the first series you get 0.99 in the first quarter of an hour. Between 80 and 100 minutes it is 0.66, and at the end 0.45. Something is holding the reaction, and there is more of it each minute. The only thing that grows is the product.

::: example ex:whl-brake (Is it the product?)
A suspicion is not a proof. So the two chemists put some product in from the start (@fig:whl-opening).

| Run | $\ce{HBr}$ at the start | $x$ after 25 min |
| --- | --- | --- |
| 1 | 0 | 0.1194 |
| 2 | 0 | 0.1191 |
| 3 | 0.920 | 0.1068 |
| 4 | 1.250 | 0.0916 |
| 5 | 1.692 | 0.0806 |

Runs 1 and 2 are the same run twice, and they differ by 0.0003. So a difference of 0.01 is large. Runs 3, 4 and 5 are lower by 10, 23 and 32 percent. All else is equal, so the hydrogen bromide does it. (For these runs the direction is sure and the size is not: the law below asks for a stronger effect than they have. @sec:the-tables-of-1907 comes back to it.)
:::

But a brake for whom? The bromide could spoil the hydrogen or the bromine. Compare two series. In the first there is much hydrogen and little bromine, and in the third it is the other way round. When the product *per bromine* goes up fast, the reaction falls behind fast. When the product per hydrogen goes up fast, it falls behind only a little. So the brake pulls at the bromine. After some trying they found a form that holds for all runs.

::: law law:whl-1907 (The law of 1907) {evidence=lab:whl-the-tables-of-1907 lean="none: a law found from measured numbers"}
For $\ce{H2 + Br2 -> 2HBr}$ in the gas between about 225 and 301 °C, in the dark, the rate is
$$ r = \frac{k\,[\mathrm{H_2}]\,[\mathrm{Br_2}]^{1/2}}{1 + \dfrac{[\mathrm{HBr}]}{10\,[\mathrm{Br_2}]}}. $$ {#eq:whl-1907}
:::

(The paper counts the product in pairs, so it has a 5 where we have the 10. It also puts the 5 in another place, so its constant is 5 times ours.)

Read the lower line in words. When there is ten times as much bromide as bromine, the sum is 2, and the reaction runs at half speed. *Ten to one, and half of the speed is gone.* And look what is not in the law: the bromide has no term with a minus sign in front of it. It takes nothing away. It *divides*.

::: example ex:whl-one-series (Eight points, one constant)
Does @eq:whl-1907 follow the first series? At 301.3 °C all runs together gave the paper $k$ = 0.0856 in its own units. Start at $x = 0$ and let the law go forward in small steps of time.

| Time, min | 14.5 | 24.5 | 34.5 | 49.5 | 79.5 | 99.5 | 124.5 | 149.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ measured | 0.0669 | 0.0985 | 0.1262 | 0.1644 | 0.2093 | 0.2306 | 0.2502 | 0.2619 |
| $x$ from the law | 0.0654 | 0.1004 | 0.1292 | 0.1635 | 0.2098 | 0.2299 | 0.2475 | 0.2595 |
| $x$ without the brake | 0.0670 | 0.1043 | 0.1360 | 0.1749 | 0.2302 | 0.2551 | 0.2764 | 0.2890 |

The largest distance is 0.003, about one part in a hundred of what there was to react. Without the brake the last point would be 0.289 in place of 0.262, nine times as far away.
:::

How well do these numbers know the 10? You can try it in @fig:whl-fit. Move the constant of the brake until the line meets the eight points.

::: figure fig:whl-fit {fig=p4-10-fit-the-brake width=1 interactive=fit-the-brake}
The first series with three lines: a brake that is too strong (2), the brake of the paper (10), and no brake. In the reader you move the number yourself. Points: [@bodenstein1907], Table 4.
:::

You will find that 9 or 12 are nearly as good as 10. With all 64 readings at this temperature the best number is 11, and for 10 the typical distance is only a little larger (0.0026 against 0.0025). So say *about ten*. The paper prints 5.00, which is 10.0 in our counting, and the two zeros promise too much.

## What slows it, and what does not {#sec:whl-what-slows}

Perhaps each foreign gas gets in the way? They tried that too. @fig:whl-list has the result. Water vapour, air and the vapour of a heavy liquid did nothing. More glass in the vessel did nothing. Only hydrogen bromide slowed the reaction, and iodine did it even more strongly.

::: figure fig:whl-list {fig=p4-10-iodine-is-a-stronger-brake width=1}
What was added, and what it did. The weight of the molecule does not matter: carbon tetrachloride is almost twice as heavy as hydrogen bromide. Data: [@bodenstein1907], Table 13 and page 175.
:::

So here is all that was known in 1907. The rate goes with the root of the bromine. The product is a brake, and more bromine loosens it. Iodine is a brake too. Nobody could say why.

Stop here for a minute and try it yourself. *Which steps of atoms and molecules would give a law like this?*

::: check chk:the-strange-law
1. You start with twice the hydrogen and four times the bromine. By which factor is the start faster?
2. At one moment there is five times as much bromide as bromine. Which part of its free speed does the reaction have?
3. The law of a reaction that runs back has a term with a minus sign. The law of 1907 has a sum under the line. How would the two end differently, if you wait long enough?
4. Read the order from @fig:whl-check-half.
:::

::: figure fig:whl-check-half {fig=p4-10-check-order-half width=0.8}
For check question 4. The rate at the start against the concentration of an invented substance. Both axes go up in factors.
:::
