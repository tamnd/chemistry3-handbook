---
title: Follow the tangent
---

Guess an oxonium concentration of 3 mmol/L for our ethanoic acid. The test says: too much plus, by a good deal. Halving would only write down "too high" and go to the middle. But you can also ask how *steeply* the difference changes at this place. If you know how far off you are, and how fast that shrinks when you move, you can say how far to move.

It is the sum of a walker. The valley lies 200 metres below me, and the path loses 100 metres in each kilometre. So I walk two kilometres. This is right if the path keeps its slope. If it does not, I will stand somewhere near, and do the sum again from there.

## The triangle {#sec:num-triangle}

To see whether the method works, take an equation whose answer you can find in another way too. In ethanoic acid with 0.10 mol/L there is almost no hydroxide. Without it the balance becomes the quadratic equation of @sec:pro-by-hand. Write $x$ for the oxonium in mmol/L, to be rid of the powers of ten. Then
$$ F(x) = x^2 + \qty{0.01738}{}\,x - \qty{1.738}{} $$ {#eq:num-quadratic}
must be zero. Its slope is $F'(x) = 2x + 0.01738$. The little dash is a second way to write the derivative of @sec:the-slope-at-a-point.

::: derivation der:num-newton (A jump along the tangent) {lean="none: one line of algebra from the slope of a tangent"}
You stand at $x_n$, where the curve has the height $F(x_n)$. Lay the tangent there. It goes down by $F'(x_n)$ for each step of 1 to the left, so it reaches zero after a way of $F(x_n)/F'(x_n)$. That is the next guess:
$$ x_{n+1} = x_n - \frac{F(x_n)}{F'(x_n)}. $$ {#eq:num-newton}
The minus sign takes care of the direction. If the height is negative, or the slope is, the same rule sends you to the right.
:::

This is the [method of Newton]{.idx}. @fig:num-tangent-jump shows two jumps.

::: figure fig:num-tangent-jump {fig=f1-13-tangent-jump width=1}
Two tangents for ethanoic acid with 0.10 mol/L, from a start at 3 mmol/L. Each triangle has the height $F$, and its slope is $F'$. The foot of the first is the start of the second.
:::

::: example ex:num-tangent (Three jumps by hand)
Start at $x = 3$. The height is $9 + 0.052 - 1.738 = 7.314$ and the slope is $6.017$. The way is $7.314/6.017 = 1.216$, and you land at $3 - 1.216 = 1.784$.

Now it is your turn, with a pocket calculator. From 1.784 the next two landings are 1.372 and 1.311. One more jump gives 1.3097, and after that these four decimals do not change any more. So $h = 1.3097\times10^{-3}$ and the pH is 2.88.

The formula for quadratic equations says the same: $\tfrac{1}{2}\left(-0.01738 + \sqrt{0.01738^2 + 4 \times 1.738}\right) = 1.3097$.
:::

## Twice as many digits {#sec:num-digits-double}

Put the errors of the four landings in a row: 0.47, 0.063, 0.0014, 0.000 000 8. This does not look like halving. @fig:num-digits-double compares the two.

::: figure fig:num-digits-double {fig=f1-13-digits-double width=1}
How wrong a guess is after each step, in mmol/L. On the left, what halving promises, from the interval from 1 to 4. On the right, what the tangents did, from the start at 3. The length of a bar is the number of right digits.
:::

Halving adds the same small piece to the bar in each step. Three steps and a bit buy one digit. The tangent *doubles* the bar. For our equation you can even prove it.

::: derivation der:num-double (The error is squared) {lean="none: a few lines of algebra on a quadratic equation"}
Write $r$ for the root and $e = x - r$ for the error of a guess $x$, and $K$ for the number 0.01738 in @eq:num-quadratic. At the root $r^2 + Kr = 1.738$. So
$$ F(x) = x^2 + Kx - r^2 - Kr = (x - r)(x + r + K) = e\,(2x + K - e). $$
In the last step $r$ was written as $x - e$. Divide by the slope $2x + K$:
$$ \frac{F(x)}{F'(x)} = e - \frac{e^2}{2x + K}. $$
The jump takes this away from $x$. The first $e$ would bring you home, and what is left over is the new error:
$$ e_\mathrm{new} = \frac{e^2}{2x + K}. $$ {#eq:num-double}
:::

Test it. The second landing is wrong by 0.063 at $x = 1.372$. The square is 0.0040, and divided by 2.76 it is 0.0014. That is the error of the third.

An error of a thousandth becomes one of about a millionth, and then one of about a million-millionth. Near a root every curve that is smooth and not flat behaves in this way, since a small piece of it looks like a piece of a parabola. The formula also has a warning in it. The square of a *large* error is still larger. The doubling begins only when you are near.

A good start is therefore worth much. The short formula of @sec:pro-short gives one for nothing: $\sqrt{1.738} = 1.3183$. One jump from there lands at 1.3097. For many acids "the short formula and one tangent" is all that you will ever need.

## A jump to nowhere {#sec:num-jump-to-nowhere}

With the hydroxide and everything multiplied out, the balance is a cubic, @eq:pro-cubic. In mmol/L it reads
$$ F(x) = x^3 + \qty{0.01738}{}\,x^2 - \qty{1.738}{}\,x - \qty{0.000}{}\,000\,000\,17. $$ {#eq:num-cubic}
The last number is so small that you may forget it for now. The slope is $3x^2 + 0.03476\,x - 1.738$. The root that we want is still 1.3097. But a cubic can have three roots, and @fig:num-tangent-fails shows that this one has.

::: figure fig:num-tangent-fails {fig=f1-13-tangent-fails width=1 interactive=tangent-start}
The cubic of ethanoic acid, with a first tangent from 0.5, from 0.7 and from 1.0 mmol/L. The two hollow points are the other roots. One is negative, and one lies so close below zero that you cannot see the gap.
:::

::: example ex:num-bad-start (Three neighbours, three ends)
Start at 0.5 mmol/L. This is not a silly guess, since it means pH 3.3. The height is $0.125 + 0.0043 - 0.869 = -0.740$ and the slope is $0.75 + 0.0174 - 1.738 = -0.971$. The way is $0.740/0.971 = 0.762$, and with the two minus signs you go *left*, to $0.5 - 0.762 = -0.262$. The next landings are 0.023 and $-0.000\,02$, and then it stands still a hair below zero.

Start at 0.7. The curve is almost level there, so the tangent is long. You land at $-2.85$, and the jumps end at $-1.327$.

Start at 1.0. You land at 1.56, then at 1.36, 1.312 and 1.3097.
:::

All three runs stop. In each case the last number solves @eq:num-cubic to all digits of the calculator. Only one of them is a concentration. A program that prints $-1.327$ has made no mistake in its sums. It has solved the equation, and nobody told it that a concentration cannot be negative.

What decides? Look at the picture again. The curve has a lowest point at 0.755. To the left of it the curve goes down, so a tangent from there leads away from our root. Close to the lowest point the tangent is nearly level and can throw you any distance. To the right of it everything is good. There the curve rises and bends upward, and a tangent lies below such a curve. So each landing is at the root or to the right of it, and you come down to the root like someone on a staircase.

This gives a rule for concentrations: *begin on the high side.* The fence $c + \sqrt{K_\mathrm{w}}$ of @thm:num-one-root is always a safe start for this cubic. It may be slow. From 100 mmol/L the first jumps take away only a third of the value each, and it needs a dozen to get near. But it does not get lost.

## The best of both {#sec:num-both}

Halving is slow and never fails. The tangent is fast and sometimes jumps out of the window. Nobody forces you to choose. Keep an interval that has the root inside, and try the tangent first. Did it land inside the interval? Then take the point. If not, take the middle instead. In both cases test the sign, and throw away the part without the root. @fig:num-both-together shows one round.

::: figure fig:num-both-together {fig=f1-13-both-together width=1}
A safe tangent. The worst that can happen is one step of halving.
:::

Library programs work on this principle. One that many chemists use, `brentq` in the Python library SciPy, asks you for two numbers with a change of sign between them, and refuses to begin without [@scipybrentq2026]. Now you know why it asks. It also needs no formula for the slope. It takes the slope from the points that it has already tested, as you would with a ruler.

## Carbon dioxide at 50 bar {#sec:num-gas}

The method is not only for acids. One mole of carbon dioxide is pressed to 50 bar at 300 K. What volume does it take? The equation of van der Waals, @eq:gas-van-der-waals, gives a pressure for each volume. Here you have the pressure and want the volume, and that is the hard direction. @fig:num-gas-jump shows the way.

::: figure fig:num-gas-jump {fig=f1-13-gas-jump width=1}
The pressure of one mole of carbon dioxide at 300 K. The start is the volume of the simple law. The first tangent goes a little too far, and the second comes back.
:::

::: example ex:num-vdw (The volume of a real gas)
Take $a = 3.66$ L² bar/mol² and $b = 0.0428$ L/mol, as in @ex:gas-real, and $RT = 24.943$ L bar/mol. The simple law says $V = 24.943/50 = 0.4989$ L. Use this as the start. The real pressure there is
$$ \frac{\qty{24.943}{}}{\qty{0.4561}{}} - \frac{\qty{3.66}{}}{\qty{0.4989}{}^2} = \qty{54.69}{} - \qty{14.71}{} = \qty{39.98}{}\ \mathrm{bar}, $$
so 10.02 bar are missing. The slope is
$$ -\frac{\qty{24.943}{}}{\qty{0.4561}{}^2} + \frac{2 \times \qty{3.66}{}}{\qty{0.4989}{}^3} = -\qty{119.9}{} + \qty{58.9}{} = -\qty{61.0}{}\ \mathrm{bar/L}. $$
You must press harder, and the volume must shrink by $10.02/61.0 = 0.164$ L. That gives 0.335 L. The same sum there gives 0.363 L, and the next one 0.3644 L, where it stays.
:::

The real gas takes 0.36 L, more than a quarter less than the simple law says, because its molecules pull at one another. Three jumps were enough, and the start came from a law that you knew to be wrong. A wrong law is often a good first guess.

One caution goes with it. For the acid you had a proof that there is one root. For this gas you have none. At 300 K and 70 bar the same equation has *three* volumes, at about 0.100, 0.146 and 0.153 L. The tangent will find one of them and will not mention the others. Which of the three belongs to a gas and which to a liquid is a question for volume P3. That there are three is a question for you, before you begin.

::: check chk:follow-the-tangent
1. Use @eq:num-newton on $F(x) = x^2 - 2$ with the start $x = 1.5$. Do two jumps and compare with $\sqrt{2} = 1.414\,213\,6$.
2. A guess is right to three digits. About how many digits are right after one jump, and after two? How many more guesses does halving need for the same?
3. In @fig:num-tangent-fails, where does the first tangent land when the start is exactly at the lowest point?
4. Why is the volume of the simple law a better start for carbon dioxide at 5 bar than at 50 bar?
5. A program gives $-0.0013$ mol/L for the oxonium in ethanoic acid with 0.10 mol/L. What has it done, and what do you change?
:::

Both methods look for one number. A reaction does not stand still, and its answer is a whole curve. In @sec:a-rule-for-the-slope you followed such a curve with a ruler, one short piece after the other. There too the tangent told you where to go next. Can we do that with numbers, and how wrong will it be?
