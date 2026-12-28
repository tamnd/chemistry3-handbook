---
title: Three shapes from one number
---

Roll a sheet of paper to a pointed cone. Lay a second one beside it, a third, a tenth, each with its point in the middle. They go round, and the ring closes. Now take plain tubes, as wide at one end as at the other. Lay them side by side, and you get a wall that never turns. The cones do not know what a ring is, and the tubes know nothing of a wall. *The shape of the piece became the shape of the crowd.* When pieces find their order without a plan and without a builder, chemists call it **self-assembly**.

## A number for a cone {#sec:pck-number}

How pointed is a molecule? Compare it with a straight tube. A tube with the floor $a$ and the length $l$ has the volume $a\,l$. The tails of the molecule have only the volume $v$. The quotient tells how full the tube is.

::: definition def:pck-packing-number (Packing number) {lean="none: a definition, with nothing to prove"}
A surfactant has tails with the volume $v$ that reach the length $l$ at most, and at the edge between oil and water its head takes the area $a$. Its *packing number* is
$$ p = \frac{v}{a\,l} . $$ {#eq:pck-number}
It has no unit.
:::

You may know this number from the lipids of Volume B1, where it sorted balls from sheets (@law:lip-packing). There the limit for the ball was derived, and the two others were only named. Here we want all three. We also ask what moves the number.

For a tail with $n$ carbons in a straight chain the two lengths of the drawing are known well enough:
$$ v = (\qty{0.0274}{} + \qty{0.0269}{}\,n)\ \text{nm}^3, \qquad l = (\qty{0.15}{} + \qty{0.1265}{}\,n)\ \text{nm} $$ {#eq:pck-tail}
[@nagy2022]. For twelve carbons that is 0.350 nm³ and 1.67 nm, the tail of *our guide*, sodium dodecyl sulfate. The third quantity is another matter. The area $a$ stands on no list. It is the place where a bargain ends: the oily parts want to touch as little water as possible, so they pull the heads together, and the heads push each other apart. *Salt, heat and a neighbour with another charge change this bargain, and so they change $a$.*

::: figure fig:pck-three-solids {fig=p8-09-three-solids width=1}
One cone, a flatter cone and a tube, and what many of them make: a ball, a rod and a sheet. All three are cut open. In the real thing the tails are bent and move, and they are a liquid.
:::

## Three limits {#sec:pck-three-limits}

::: theorem thm:pck-three-limits (Ball, rod, sheet) {lean="none: solid geometry with one physical condition, that no tail is longer than l"}
Let the inside of a crowd be filled with tails, with no hole and no water, and let no place in it be farther from the edge than $l$. Then
$$ \text{a ball needs } p \le \tfrac13, \qquad \text{a long rod } p \le \tfrac12, \qquad \text{a flat sheet } p \le 1 . $$ {#eq:pck-limits}
:::

::: derivation der:pck-three-limits (Volume over area, three times) {lean="none: volumes and areas of three solids"}
Take a crowd of $N$ molecules. The inside has the volume $Nv$, and its edge has the area $Na$. So for each shape
$$ \frac{v}{a} = \frac{\text{volume}}{\text{area}} . $$

- *Ball* of radius $r$: $\dfrac{\tfrac43\pi r^3}{4\pi r^2} = \dfrac r3$.
- *Rod* of radius $r$ and length $L$, without its two ends: $\dfrac{\pi r^2 L}{2\pi r L} = \dfrac r2$.
- *Sheet* of two layers with the thickness $2r$ and the side area $S$ on each side: $\dfrac{2r\,S}{2S} = r$.

The middle must be filled with tails, and no tail reaches farther than $l$. So $r \le l$ in each of the three. Divide by $l$. Then $p = v/(al)$ is at most $\tfrac13$, $\tfrac12$ and $1$.
:::

::: figure fig:pck-limits-derived {fig=p8-09-three-limits-derived width=1}
The derivation in one row. For each solid the volume behind one square nanometre of its edge is a third, a half or the whole of the radius.
:::

Read the theorem with care. It says which shapes are *allowed*, not which one comes. With $p = 0.2$ all three are allowed. Why does a soap then choose the ball? Because small crowds share the room better. For the same head area and the same soap, more small crowds are more free things that swim about, and this disorder is worth something. *So of all shapes that the tails allow, the smallest wins.* For $p$ up to a third these are balls, from a third to a half rods, and from a half to one sheets. What if $p$ is above one? Then the tails are wider than the head, and the sheet wants to bend the other way, with the water inside.

::: figure fig:pck-ball-limit {fig=p8-09-ball-limit width=1}
Why the radius ends at $l$. Left: the tails reach the middle. Right: the ball is too large, and a hole opens in it. Nothing fills it, so this ball does not exist.
:::

::: example ex:pck-c12 (How much room must a head take?)
*The question.* A tail has twelve carbons, $v = \qty{0.350}{nm^3}$ and $l = \qty{1.67}{nm}$. Which head areas allow a ball, a rod, a sheet?

*The way.* Solve @eq:pck-number for $a$, so $a = v/(p\,l)$, and $v/l = \qty{0.210}{nm^2}$.

- ball: $a \ge 3 \times 0.210 = \qty{0.63}{nm^2}$
- rod: $a \ge 2 \times 0.210 = \qty{0.42}{nm^2}$
- sheet: $a \ge \qty{0.21}{nm^2}$

*Look back.* A square with 0.63 nm² has a side of 0.8 nm, and the one with 0.21 nm² has 0.46. *Between a ball and a sheet lie three tenths of a nanometre in the room between two heads.* This is why so little is needed to change the shape.
:::

::: figure fig:pck-ruler {fig=p8-09-ruler-of-p interactive=pck-ruler-of-p width=1}
The packing number as a ruler, for a tail with twelve carbons. On the website you pull at the head area and see which shape is the smallest one allowed.
:::

::: example ex:pck-how-many (Sixty in a ball for 56)
*The question.* A round ball with the radius 1.67 nm has room for $\tfrac43\pi\,(1.67)^3/0.350 = 56$ tails. A real one has about sixty and more. What does it look like?

*The way.* Let us make a short rod with two round ends, all with the radius $l$. The ends together are one ball and hold 56. The four that are left need $4.3 \times 0.350 = \qty{1.5}{nm^3}$, and a rod of this radius has $\pi\,(1.67)^2 = \qty{8.76}{nm^3}$ in each nanometre. So the middle part is 0.17 nm long. With 84 members it is 1.1 nm.

*Look back.* A ball that is a tenth of a nanometre too long is still a ball for our eyes. With 84 it is a small bean. The neutrons fit better with a flat ball than with a long one, with half axes of 1.4 and 2.1 nm at one percent of soap and 40 °C [@hammouda2013]. Our count says only that *round* is over, not which way it goes. *How much room has each head?* $4\pi\,(1.67)^2/60$ and a little more, 0.61 nm², and with 84 only 0.56. *A larger crowd means less room for the head.*
:::

## The tail that does not matter {#sec:pck-tail}

A longer tail is thinner in proportion, so it should make a more pointed cone. Should it not? Put 8, 12 and 16 carbons into @eq:pck-tail.

::: example ex:pck-chain-does-not-matter (Eight carbons or sixteen)
| Carbons | $v$, nm³ | $l$, nm | ball needs $a \ge 3v/l$, nm² | room in a round ball |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 0.243 | 1.16 | 0.63 | 27 |
| 12 | 0.350 | 1.67 | 0.63 | 56 |
| 16 | 0.458 | 2.17 | 0.63 | 94 |

*Look back.* The column with the head area does not move. Each new CH₂ brings the same volume and the same length, so the quotient $v/l$ is the thickness of a chain, 0.21 nm², and a chain is as thick at the end as at the beginning. *The tail sets the size. The head sets the shape.*
:::

::: figure fig:pck-chain-cancels {fig=p8-09-chain-cancels width=1}
The smallest head area for a ball, a rod and a sheet against the length of the tail. Three flat lines. The number of molecules in a full ball, on the right, goes up steeply.
:::

This makes the packing number easy to use. For straight tails of any length
$$ p \approx \frac{\qty{0.21}{}\ \text{nm}^2 \times \text{number of tails}}{a} . $$ {#eq:pck-short}

## A second tail {#sec:pck-second-tail}

Now to your prediction. The molecule gets a second tail, and the head keeps its area, say 0.60 nm². The volume doubles, and the length does not. So $p$ doubles, from 0.35 to 0.70. *It jumps over the rods and lands among the sheets* (@fig:pck-second-tail). It makes neither larger balls nor smaller ones.

::: figure fig:pck-second-tail {fig=p8-09-second-tail width=1}
One tail, two tails, and two tails of which one has a kink. The head is the same in all three. Below each stands its packing number for 0.60 nm².
:::

Nature uses this. The molecules of a cell membrane have two tails, and they make sheets. The soap that washes your hands has one. The third molecule in the figure has a kink in one tail, as many oils have. It is a little shorter and a little wider, so its number is higher still.

How well does this simple number work? It is a rule for sorting. It takes the tails as an oil without holes and the head as an area with a sharp edge, and it cannot say what $a$ is. You must take $a$ from a measurement or guess it, and then the third decimal means nothing. What it says well is the *direction*: what makes the head smaller pushes a crowd from ball to rod to sheet, and never the other way.

::: figure fig:pck-check-shapes {fig=p8-09-check-guess-the-shape width=1}
For the check: four molecules with their head areas. All tails have twelve carbons.
:::

::: check chk:pck-shapes
1. Which shape do you expect for each molecule in @fig:pck-check-shapes?
2. Molecule A gets a tail with 18 carbons in place of 12. Does its shape change? What does change?
3. The rod limit needs a rod without ends. What do you need at the ends, and which head area would suit there?
4. A friend writes: "$p = 0.30$, so a sheet is impossible." What is wrong?
:::
