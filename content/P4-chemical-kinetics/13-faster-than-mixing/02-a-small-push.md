---
title: A small push
---

Every method so far begins with two liquids that have not met. Then they must be mixed, and mixing is slow. So leave it out. *Begin with a mixture that has reacted long ago.*

## At rest, and then not {#sec:jum-at-rest}

At equilibrium a mixture looks dead, and it is not. A and B meet and become C, and as many C fall apart (@def:far-equilibrium in P2). Nothing changes in the sum. Now change the conditions suddenly, by a little: a bit warmer, a bit more pressure. The two rates change by different amounts. The old amounts no longer fit, and there is a *new* rest, close to the old one. The mixture moves toward it, by itself.

::: figure fig:jum-push-and-watch {fig=p4-13-push-and-watch width=1}
At rest, a push, and a new rest. The reaction begins everywhere at the same moment, because everything is mixed already. Nobody pours anything, and the push may be as quick as a flash. A drawing.
:::

In @fig:jum-push-and-watch no hand has to be faster than the reaction. The *push* must be fast, and a push can be an electric spark. This is what Manfred Eigen did in Göttingen in the 1950s. His methods have the name *relaxation*, which means a return to rest. Physicists used the word long before for a stretched thread that slowly gives way.

What does such a return look like? You might expect that the order of the reaction decides. A mixture with one partner goes down in one way and a mixture with two partners in another. Far from rest this is so. But the push is small, and something nice happens.

## Near rest all curves are alike {#sec:jum-all-alike}

Let $x$ be the distance from the new rest. The net rate of the reaction depends on $x$, and at $x = 0$ it is zero, because this is what rest means. So its curve goes through zero there. Now look at a piece of the curve so small that you cannot see its bend. It is a straight line through zero. A rate that is proportional to the distance is an exponential, whatever the order was.

::: figure fig:jum-same-end-for-each-order {fig=p4-13-same-end-for-each-order width=1}
Three reactions with different laws, on a logarithmic axis. Far from rest each goes its own way. Near rest all three are straight lines with the same slope. Computed.
:::

@fig:jum-same-end-for-each-order shows it for three laws. It is the same thought as with a swinging pendulum. For small swings all of them are alike, and only one number is left, the time.

::: law law:jum-small-push (A small push) {lean="none: a curve near a zero is replaced by its tangent, with a condition on the size"}
One reaction is near its rest, and $x$ is its distance from there. If $x$ is small against the amounts at rest, then
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -\frac{x}{\tau}, \qquad x = x_0\,e^{-t/\tau}, $$ {#eq:jum-small-push}
for every order of the reaction. The time $\tau$ depends on the rate constants and on the amounts at rest, and *not* on the size of the push.
:::

::: definition def:jum-relaxation-time (Relaxation time) {lean="none: a definition, with nothing to prove"}
The **relaxation time** $\tau$ is the time in which a small distance from rest falls to $1/e$ of its value, that is to 37 percent.
:::

(The half-life of the distance is $0.693\,\tau$, as always with an exponential. We have met the letter $\tau$ before, for a sensor that runs behind in @def:rat-late-sensor. It is the same mathematics.)

## Two constants in one time {#sec:jum-two-constants}

Now the number. What is $\tau$ for $\ce{A + B <=> C}$? There are three lines, and one of them drops a term. Watch for it.

::: derivation der:jum-relaxation (The relaxation time of A + B ⇌ C) {lean="none: a small square is dropped, and the section tests with numbers how small it must be"}
*Line 1. Count from the new rest.* Write $[\mathrm{A}]$, $[\mathrm{B}]$ and $[\mathrm{C}]$ for the amounts at the new rest. After the push there is still $x$ too much of A, so there is $x$ too much of B too, and $x$ too little of C. The rate is
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -k_1([\mathrm{A}] + x)([\mathrm{B}] + x) + k_{-1}([\mathrm{C}] - x). $$

*Line 2. Multiply, and put terms of a kind together:*
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = \underbrace{-k_1[\mathrm{A}][\mathrm{B}] + k_{-1}[\mathrm{C}]}_{\text{zero, because this is the rest}} - \left(k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}\right)x - k_1x^2. $$ {#eq:jum-with-the-square}

*Line 3. Drop the square.* When $x$ is one percent of the amounts, $x^2$ is one percent of one percent. What remains is @eq:jum-small-push with
$$ \frac{1}{\tau} = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}. $$ {#eq:jum-relaxation}
:::

@fig:jum-from-square-to-line shows line 2 as an area. The product is a rectangle. A little more of A gives a thin strip, a little more of B another strip, and both together a tiny square in the corner. The strips are the law. The square is what we drop.

::: figure fig:jum-from-square-to-line {fig=p4-13-from-square-to-line width=1}
The product $([\mathrm{A}] + x)([\mathrm{B}] + x)$ as an area. Two strips are proportional to $x$. The corner is $x^2$. In the picture $x$ is 15 percent, and the corner is already small.
:::

::: law law:jum-relaxation (Two constants from one line) {lean="none: follows from the derivation der:jum-relaxation"}
For $\ce{A + B <=> C}$ and a small push,
$$ \frac{1}{\tau} = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}, $$
with the concentrations at the new rest. The constants $k_1$ and $k_{-1}$ are those *after* the push, so at the new temperature or the new pressure. So $1/\tau$ against $[\mathrm{A}] + [\mathrm{B}]$ is a straight line. Its slope is $k_1$, and it starts at $k_{-1}$.
:::

Both ways, forward and back, are in one measured time. Many people find this odd at first. But both pull in the same direction: more A than at rest means more meetings, and less C than at rest means less falling apart. *Both help to close the gap, so their constants add.* You know this from @der:req-return in F1, where a mixture $\ce{A <=> B}$ comes home with $k_1 + k_{-1}$.

::: figure fig:jum-relaxation-line {fig=p4-13-relaxation-line width=1}
$1/\tau$ against the sum of A and B at rest, for the example. The slope gives the way forward. The start gives the way back. The three points are invented.
:::

::: example ex:jum-two-constants (Three times, two constants)
A push on $\ce{A + B <=> C}$ at three mixtures gave three times. (Invented.)

| $[\mathrm{A}] + [\mathrm{B}]$ at rest, mmol/L | $\tau$, µs | $1/\tau$, 1/s |
| --- | --- | --- |
| 0.10 | 909 | 1,100 |
| 0.30 | 769 | 1,300 |
| 1.0 | 500 | 2,000 |

*The slope.* From the first to the last point: $(2000 - 1100)/(0.90 \times 10^{-3}) = \qty{1.0e6}{L/(mol.s)}$. This is $k_1$.

*The start.* $1100 - 1.0 \times 10^{6} \times 0.10 \times 10^{-3} = \qty{1000}{s^{-1}}$. This is $k_{-1}$.

*A test.* The middle point should be $1000 + 300 = 1300$. It is.

*And a gift.* The two constants together give the equilibrium constant, $K = k_1/k_{-1}$ = 1000 L/mol. If somebody has measured $K$ from the amounts at rest, both numbers must agree. If they do not, the mechanism is not $\ce{A + B <=> C}$.
:::

That last line is worth a second look. A stopped flow with much B can give a line of this kind too, but it must mix first. A push mixes nothing. So it gives you both constants even for reactions that are over before any mixer is done, and a test on top of it.

In @fig:jum-push-the-mixture you can move the sum and the size of the push, and see what the time does.

::: figure fig:jum-push-the-mixture {fig=p4-13-push-the-mixture width=1 interactive=push-the-mixture}
The distance from rest after a push, for three mixtures of the example. In the reader you choose the sum of A and B and the size of the push, and read $\tau$ from the curve and from the law.
:::

## How small is small? {#sec:jum-how-small}

"Small" is no number. Let us get one. Take the hard case, where the reaction has as much of A and B as of the constant of falling apart.

::: example ex:jum-how-small (The error of the exponential)
Let $[\mathrm{A}] = [\mathrm{B}] = K_\mathrm{d} = k_{-1}/k_1$ at rest. Then @eq:jum-relaxation gives $1/\tau = 3k_1K_\mathrm{d}$. After a push of $p$ percent of [A] we follow @eq:jum-with-the-square with its square, and ask how much is left at $t = \tau$. The exponential says 0.368.

| Push, percent of [A] | 1 | 5 | 10 | 30 |
| --- | --- | --- | --- | --- |
| Left at $t = \tau$ | 0.367 | 0.364 | 0.360 | 0.346 |

*What this says.* Even a push of 10 percent makes an error of only 2 percent, and few instruments see that. A push of 30 percent makes one of 6 percent. The true curve is a little *faster*, because too much of A and too much of B help each other to meet. With a push in the other direction it is a little slower: 0.393 after a push of −30 percent.
:::

::: figure fig:jum-how-small-is-small {fig=p4-13-how-small-is-small width=1}
What is left at $t = \tau$, against the size of the push. Full line: with the square. Dashed: the exponential, 0.368. Both agree where the push is small. Computed.
:::

A temperature jump of a few degrees moves most equilibria by a few percent. So the condition of @law:jum-small-push is not hard to meet. The hard thing is another one: a small push makes a small signal, and the noise does not get smaller. The craft of these methods is to see a change of one percent in some millionths of a second.

::: check chk:a-small-push
1. A mixture $\ce{A <=> B}$ at rest gets a push. $k_1$ = 30 and $k_{-1}$ = 70 per second. What is $\tau$?
2. You double the push. What happens to $\tau$, and what happens to the signal?
3. Read $k_1$ and $k_{-1}$ from the line in @fig:jum-check-relaxation-line. What is $K$?
4. Why must the *new* rest stand in the law, and not the old one? When does it hardly matter?
:::

::: figure fig:jum-check-relaxation-line {fig=p4-13-check-relaxation-line width=0.8}
For check question 3. Invented points for $\ce{A + B <=> C}$.
:::
