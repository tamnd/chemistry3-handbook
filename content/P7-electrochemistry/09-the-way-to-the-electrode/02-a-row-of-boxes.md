---
title: A row of boxes
---

Nobody can say where one particle will be after a second. It is hit from all sides and jumps about. So how can there be a law for a crowd of them? Take a pencil and a sheet with squares, and you will find it yourself.

## One rule {#sec:way-one-rule}

Cut the liquid beside the metal into thin boxes, all with the same width. Let time go in steps as well. In each step every particle jumps by one box, and a coin decides whether it goes to the left or to the right.

What is in a box after the step? Nobody who was there has stayed. From the left neighbour half of its particles have come, and from the right neighbour half of its particles too. So
$$ \text{new amount} = \tfrac12\,(\text{left neighbour} + \text{right neighbour}). $$ {#eq:way-mean}
*Each box becomes the mean of its two neighbours.* That is the whole rule.

::: figure fig:way-three-boxes-one-rule {fig=p7-09-three-boxes-one-rule width=1}
The rule of the mean. Half of each neighbour jumps into the box in the middle. With many particles in each box the scatter of the coins does not matter.
:::

Now put a metal at the left end. It eats every partner that touches it, so its box stays at 0 forever. At the start all other boxes are full, and we call this amount 1.

::: example ex:way-pencil-grid (Six steps with a pencil)
The metal has 0 in its box and all other boxes have 1. Carry the row forward for six steps. How steep is the rise beside the metal?

| step | metal | box 1 | box 2 | box 3 | box 4 | box 5 | box 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0.5 | 1 | 1 | 1 | 1 | 1 |
| 2 | 0 | 0.5 | 0.75 | 1 | 1 | 1 | 1 |
| 3 | 0 | 0.375 | 0.75 | 0.875 | 1 | 1 | 1 |
| 4 | 0 | 0.375 | 0.625 | 0.875 | 0.938 | 1 | 1 |
| 5 | 0 | 0.313 | 0.625 | 0.781 | 0.938 | 0.969 | 1 |
| 6 | 0 | 0.313 | 0.547 | 0.781 | 0.875 | 0.969 | 0.984 |

*One of them.* In step 3 box 1 has the neighbours 0 and 0.75, so it becomes 0.375.

*The rise.* From the metal to box 1 the amount rises by 0.313 after six steps. After one step it rose by 0.5. The hollow gets wider, and its wall gets less steep.

*Compare.* The exact law of the next section gives a rise of 0.326 at this time. The pencil has 0.959 of it, so it is 4 percent too low.
:::

::: figure fig:way-walk-the-row {fig=p7-09-walk-the-row width=1 interactive=p7-walk-the-row}
The row of boxes after 0, 1, 4 and 16 steps. In the moving picture you go forward step by step. The curve there is the exact law of the next section. The metal at the left eats, and the hollow grows into the liquid.
:::

No particle in this game knows where the metal is. None of them goes there on purpose. Still, the crowd fills the empty place, and it does so because of a count: *from a full box more particles jump than from an empty one.*

## From a count to a law {#sec:way-count-to-law}

Boxes are for a pencil. For a formula we need slopes. The step from one to the other is short.

::: derivation der:way-two-laws (Two laws from one count) {lean="none: a short count on boxes, checked by the pencil grid"}
*Set up.* A box has the width $h$, and a step takes the time $\tau$. The concentration in it is $c$, so a box with a window of 1 m² holds the amount $ch$.

*One border.* In a step half of the left box jumps to the right through the border, and half of the right box jumps to the left. The net amount through 1 m² in one second is
$$ J = \frac{h}{2\tau}\,(c_\mathrm{left} - c_\mathrm{right}). $$

*Make it a slope.* The two boxes are $h$ apart, so $c_\mathrm{right} - c_\mathrm{left} = h\,\frac{\partial c}{\partial x}$. This gives
$$ J = -\frac{h^2}{2\tau}\,\frac{\partial c}{\partial x}, \qquad D = \frac{h^2}{2\tau}. $$

*Two borders.* A box fills when more comes in at its left border than goes out at its right one. For the width $h$ this says $h\,\frac{\partial c}{\partial t} = J_\mathrm{left} - J_\mathrm{right}$, so
$$ \frac{\partial c}{\partial t} = -\frac{\partial J}{\partial x}. $$

*Together.* Put the first into the second:
$$ \frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2}. $$

*Check.* The rule of the mean says the same: new minus old is $\tfrac12(c_\mathrm{left} - 2c + c_\mathrm{right})$, and that is half of $h^2$ times the second derivative.
:::

The round ∂ says: change this one quantity and keep the other still. Along the row we look at one moment, and in time we look at one place.

::: law law:way-fick-one (Fick's first law) {lean="none: a law of nature, for a thin solution"}
Where the concentration has a slope, there is a stream down the slope:
$$ J = -D\,\frac{\partial c}{\partial x}. $$ {#eq:way-fick-one}
$D$ is the diffusion coefficient, in m²/s. It holds for a liquid at rest, without a field, and when the particles do not disturb each other.
:::

::: law law:way-fick-two (Fick's second law) {lean="none: follows from the first law and from the fact that nothing gets lost"}
Under the same conditions, and when $D$ is the same everywhere, each place changes with the bend of the profile:
$$ \frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2}. $$ {#eq:way-fick-two}
:::

::: figure fig:way-count-to-derivative {fig=p7-09-count-to-derivative width=1}
From a count to two laws. A count at one border gives the stream. A count at two borders gives the change of a box. Nothing else goes in.
:::

The boxes also give a real size. With $D = \qty{7e-10}{m^2/s}$ and a step of one second the width of a box is $h = \sqrt{2D\tau} = 37$ µm. The six steps of the pencil are then six seconds beside a real metal.

## The bend decides {#sec:way-bend}

The second law looks learned, but it is the rule of the mean in other clothes. Ask of each place: is it above or below the mean of its neighbours?

- *A hollow*, where the curve is bent up, lies below the mean. It fills.
- *A hump*, where the curve is bent down, lies above the mean. It empties.
- *A straight slope* is exactly the mean. Nothing changes there, although particles stream through it all the time.

::: figure fig:way-curve-says-fill-or-empty {fig=p7-09-curve-says-fill-or-empty width=1}
A profile with a hump, a straight piece and a hollow. The arrows show how the concentration changes, not how the particles move.
:::

Keep the third case in mind. A stream that does not change with time needs a straight profile. In @sec:way-ceiling it gives us the limit of a current.

::: figure fig:way-check-next-step {fig=p7-09-check-next-step width=1}
For question 1. A row of boxes between two metals. Both of them eat. You fill in the next two rows.
:::

::: check chk:a-row-of-boxes
1. Fill in the two empty rows of @fig:way-check-next-step.
2. In the row 0, 0.2, 0.4, 0.6, 0.8 no box in the middle changes any more. Is it at rest?
3. The stream in @eq:way-fick-one has a minus sign. What does it say in words?
4. You make the boxes half as wide. How long is a step now, for the same liquid?
:::
