---
title: Four words that are not the same
---

"This cover is as hard as steel. So it protects your phone from every fall." You can read sentences like this one on many boxes. Is it true? You cannot say, and the reason is not that you know too little about covers. The sentence uses one word where it needs another.

## Three words on one curve {#sec:tou-three-words}

Everyday speech has four words for a good solid: *strong*, *stiff*, *tough* and *hard*. We mix them freely. In the laboratory each of them has its own measurement, and three of them can be read from a single curve.

::: figure fig:tou-three-words {fig=m3-04-three-words-on-one-curve width=1}
Stiff is the slope at the start, strong is the highest point, tough is the area below. Data from [@schuster2026].
:::

*Stiff* is a question about small loads: how much does it give? *Strong* is a question about the largest load: how much can it bear? *Tough* asks something else. How much energy does it take before it is in two?

Now compare the two curves of @fig:tou-three-words. The steel is stiffer, and it is stronger. But the brass goes on for longer, and the area below its curve is a little larger. So the brass wins in the third word and loses in the two others. If the three words meant the same, this could not happen.

## Why the area is an energy {#sec:tou-area-is-energy}

::: derivation der:tou-area (The work in each cubic metre)
A bar has the cross section $A$ and the length $L$. The force $F$ pulls it longer by a small step $\mathrm{d}L$.

*The work of the step* is $F\,\mathrm{d}L$.

*Divide by the volume* $AL$ of the bar, for we want a number that belongs to the material:
$$ \frac{F\,\mathrm{d}L}{A\,L} = \frac{F}{A}\cdot\frac{\mathrm{d}L}{L} = \sigma\,\mathrm{d}\varepsilon . $$

This is a thin strip below the curve, as high as the stress and as wide as the step of the strain. *Add up all strips.* The work in each cubic metre is
$$ w = \int \sigma\,\mathrm{d}\varepsilon . $$ {#eq:tou-area}
:::

*Read it.* A stress of 1 MPa over a strain of 1 is one megajoule in a cubic metre. So the area comes out in MJ/m³ when you take the stress in megapascals and the strain as a plain number, not in percent.

On the straight part the area is a triangle with the base $\sigma/E$ and the height $\sigma$:
$$ w_\text{spring} = \frac{\sigma^2}{2E} . $$ {#eq:tou-spring-energy}

This part comes back when the load goes. The rest does not. It has moved rows of atoms and has become heat.

::: example ex:tou-area (Count the strips)
*The question.* How much energy does the first bar of steel 4130 take before it breaks, and how much of it is in the spring part?

*The strips.* Cut the curve of @fig:tou-three-words into strips that are 5 percent wide. Read the stress in the middle of each one. We read 404, 445, 452, 450, 442, 419 and 368 MPa. The sum is 2,980 MPa.

*The area.* Each strip is 0.05 wide, so the sum is $2\,980\times0.05 = \qty{149}{MJ/m^3}$. The last strip is not full, for the curve ends at 34 percent and not at 35. This takes away about 4. We get 145 MJ/m³. A computer that uses all readings finds 144.

*The spring part.* With $E = \qty{200}{GPa}$ and the yield strength of 337 MPa, @eq:tou-spring-energy gives $337^2/(2\times200\,000) = \qty{0.28}{MJ/m^3}$.

*Look back.* The spring holds a five-hundredth of the whole. A steel that is only allowed to be a spring takes nearly no energy. A steel that may bend takes a lot of it. This is why the front of a car is made to fold.
:::

## Four materials side by side {#sec:tou-four-materials}

::: figure fig:tou-four-materials {fig=m3-04-four-materials width=1}
Four solids, each on its own axes. Look at the numbers on the axes before you compare. The numbers in the areas are the work before the end of the curve. Data from [@schuster2026; @holthusen2026; @su2026]; the line of the glass is a model with a modulus of 70 GPa and a strength of 41 MPa, two values from tables that serve as an orientation [@wikipediayoungsmodulus2026; @wikipediatensilestrength2026].
:::

If you drew all four on the axes of the steel, the rubber would be a line on the floor and the glass a line on the wall. So read @fig:tou-four-materials with care.

The *steel* has a bit of everything.

The *glass* goes up as straight as a ruler and stops. No bend, no top, no neck. It is a spring to the last moment, and then it is in pieces. It is as stiff as aluminium, and it takes ten thousand times less energy than the steel. A solid like this is called *brittle*.

The *polyethylene* has a story of its own. After a first top at 10 MPa the stress stays nearly the same, while the wire grows to four times its length. A neck has formed here too, but it does not tear. In the neck the chains have turned into the direction of the pull, and such a bundle of chains is stronger than the rest. So the neck eats its way along the wire. When the whole wire is neck, the curve climbs again.

The *rubber* reaches a strain of 625 percent and is not torn yet. It is the least stiff of the four by far, and its stress stays the smallest. But it goes so far that its area is not small. What is special about it is not in the picture. Let it go early enough, and nearly all of the stretch comes back.

::: note {for=teachers}
The rubber is one sample of 1944. The polyethylene is a wire for garden clips, and the paper does not name its kind. For both the last reading is not marked as the break, so the areas are lower limits. There is no open measured curve for glass in this book, and the figure says so with a dashed line.
:::

## The fourth word {#sec:tou-hard}

*Hard* is not on the curve at all. It belongs to another experiment. You press one body into the other, or you draw it across, and you look at the mark.

::: definition def:tou-hardness (Hardness) {lean="none: defined by a test"}
The **hardness** of a solid is its resistance against a mark on its surface, from a point that is pressed in or drawn across it. Every test of hardness has its own scale.
:::

The oldest scale is the one of Mohs. It only asks who scratches whom. Diamond gets 10, for it scratches all the others.

::: figure fig:tou-hard-is-not-strong {fig=m3-04-hard-is-not-strong width=1}
Two tests give two orders. The numbers on the left are places on the scale of Mohs [@wikipediamohs2026]. On the right are the strengths of the bars of the class and of a pane of glass [@schuster2026; @wikipediatensilestrength2026].
:::

Look at the glass in @fig:tou-hard-is-not-strong. In the test on the left it wins against steel. In the test on the right copper beats it five times over. Both results are right. For a scratch the glass is pushed together and has nowhere to go. In a pull something else decides, and we have not found it yet.

For *metals* the two orders often agree. A row of atoms that will not glide under a point does not glide in a pull either. This is the true core of the mistake, and that is why it lives so long.

So back to the box from the beginning. *Hard* tells that the cover does not get scratches. For a fall you want to know how much energy it takes. The honest sentence would be about the word *tough*.

::: figure fig:tou-check-right-word {fig=m3-04-check-right-word width=1}
For check question 1. Four words for five gaps. One word is used twice.
:::

::: check chk:tou-four-words
1. Fill the gaps in @fig:tou-check-right-word.
2. In @fig:tou-four-materials, which material is strongest, which one is stiffest, and which one takes the most energy? Give the numbers you used.
3. A spring in a watch has to give back the energy that you put into it. Which part of the curve does it use? Would you choose a steel with a high yield strength or one with a long curve?
:::
