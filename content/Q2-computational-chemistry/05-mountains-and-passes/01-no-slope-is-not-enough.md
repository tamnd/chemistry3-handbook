---
title: No slope is not enough
---

Our walker stands in fog, and her lamp shows no slope. She could be in the deepest valley of the land. She could also stand on the top of a mountain, or in the middle of a pass road. Her lamp shows the same in all three places. So what more does she have to ask?

## Three flat places {#sec:sad-three-places}

Look at the three small lands of @fig:sad-three-places. Each has a flat place in the middle. A ball that you put there stays, if nobody breathes. Now breathe. In the valley the ball comes back. On the peak it is lost, in whatever direction it goes. On the pass it depends: along the ridge it comes back, and across the ridge it is lost.

::: figure fig:sad-three-places {fig=q2-05-valley-pass-peak width=1}
Valley, pass and peak. In each land the slope in the middle is zero. The ball is put there and gets a small push.
:::

So she has to ask how the ground *bends*, in each main direction. The ground has as many main directions as it has coordinates, and the Hessian of @def:min-hessian gives them all. In a valley it bends up along all of them (@def:min-minimum). One is enough to spoil a valley. And if it is only one, the place is a pass.

::: definition def:sad-pass (Pass) {concept=saddle-point lean="none: a definition, with nothing to prove"}
A *pass*, or first-order **saddle point**, is a shape at which all slopes are zero and exactly one curvature along the main directions is below zero. The shifts and turns of the whole molecule do not count.
:::

*Saddle* is the older word, from the seat on a horse. In front of you and behind you the leather goes up, to the left and to the right it goes down. Chemists also say *transition state* when they mean the pass of a reaction (@def:pas-pass). Volume P4 uses this word for the crowd of molecules that is on its way over the pass at a given moment. In this chapter we mean one place on the land, so we say pass.

::: figure fig:sad-two-sides {fig=q2-05-pass-from-two-sides width=1 interactive=pass-from-two-sides}
One and the same pass, seen from two sides. From the front it is the top of a hill, and from the side it is the bottom of a hollow. On a screen you turn the land with your finger.
:::

Turn @fig:sad-two-sides, or walk around it in your mind. A road over a pass goes up and then down, so for the driver the pass is the *highest* place of the trip. A person who walks along the ridge comes down to it from a mountain and goes up to the next one. For her it is the *lowest* place. Both are right. Remember the two people. The whole chapter is about them.

::: figure fig:sad-signs {fig=q2-05-signs-of-curvature width=1}
Count the curvatures below zero. The numbers belong to the test surface of Chapter 4 and to one bare peak.
:::

::: example ex:sad-curvatures (A place on the test surface)
*At (−0.8220, 0.6243) on the test surface (@eq:min-muller-brown) both slopes are zero. The curvatures are $b_{xx} = -229.3$, $b_{xy} = 612.6$ and $b_{yy} = -31.3$. What kind of place is this?*

*First guess.* Both numbers $b_{xx}$ and $b_{yy}$ are below zero, so the land falls to the left and to the right, and it falls up and down on the map as well. This looks like a peak. Wait with your answer.

*The main directions.* The mixed number 612.6 is large. For a table of two rows, the two curvatures along the main directions are (@def:eig-value)
$$ b = \frac{b_{xx} + b_{yy}}{2} \pm \sqrt{\Big(\frac{b_{xx} - b_{yy}}{2}\Big)^2 + b_{xy}^2} = -130.3 \pm \sqrt{99.0^2 + 612.6^2} = -130.3 \pm 620.55. $$
So $b_1 = -750.9$ and $b_2 = 490.2$. One is below zero and one is above. It is a pass.

*Compare.* The land falls to four sides of the map and still has a wall. The wall stands aslant. It goes from the lower left to the upper right, and there the ground rises with 490. Looking along the axes of the map is not enough.
:::

## The letter i {#sec:sad-letter-i}

A program for molecules does not print curvatures. It prints wavenumbers, because people want to compare them with a spectrum. How does a wave come from a bend?

A ball in a valley swings. A stiff valley makes it swing fast, and a heavy ball swings slowly. The wavenumber goes with the root of curvature over mass (@eq:nmd-units):
$$ \tilde\nu = \frac{1}{2\pi c}\sqrt{\frac{b}{\mu}} = 5140.5\ \text{cm}^{-1} \times \sqrt{\frac{b}{\mu}}, $$ {#eq:sad-wave}
with $b$ in $E_\mathrm{h}$/bohr² and the moving mass $\mu$ in u. Now put in a pass. Its lowest curvature is below zero, and there is no ordinary number whose square is below zero. Mathematicians write such a root with the letter $\mathrm i$, and $\mathrm i^2 = -1$. They call it an *imaginary* number. So the program prints 750i, or it is too lazy for the letter and prints −750.

::: figure fig:sad-root {fig=q2-05-square-root-of-minus width=1}
From the curvature to the printed number, for a moving mass of 1 u. Right of zero the ball swings. Left of zero nothing swings, and the program prints the root of the positive number with an i.
:::

::: definition def:sad-imaginary (Imaginary wavenumber) {concept=imaginary-frequency lean="none: a definition, with nothing to prove"}
An *imaginary wavenumber*, or **imaginary frequency**, is what @eq:sad-wave gives for a main direction with a curvature below zero. Programs print it with the letter i or with a minus sign.
:::

::: law law:sad-wave (Count the letters i) {lean="none: a counting rule for the output of programs, from the definitions"}
At a flat place, the number of imaginary wavenumbers is the number of main directions in which the ground falls. None means a valley, one means a pass. An imaginary wavenumber is no vibration: nothing swings with it, and no spectrum has a line for it.
:::

What does the size of the number say? In a valley a large wavenumber means steep walls. On a pass a large number with an i means that the ground falls off sharply, and that the moving atoms are light. Flat ammonia has 972i by HF/cc-pVDZ, and there three light atoms move. The boat of a ring of six carbon atoms has only {{BOAT_I}}i by B3LYP-D4/def2-SVP, since whole $\ce{CH2}$ groups move there (@sec:sad-boat).

::: example ex:sad-no-swing (How long is the swing of 750i?)
*A student computes the period of 750i, as one does for a line in a spectrum. He finds 44 fs. What is wrong?*

*The sum is right.* A wave of 750 cm⁻¹ has the period $1/(750 \times 2.998\times10^{10}\ \text{s}^{-1}) = 4.45\times10^{-14}$ s.

*The question is wrong.* A swing needs a force that brings the ball back. Here the force pushes it *away*, and the farther it is, the harder the push. A ball at the distance $x$ from the top feels $+|b|x$. So the distance does not go to and fro. After a short start it grows by the same factor in each equal piece of time, as money with interest does.

*What the number does say.* The distance grows by the factor $e = 2.72$ in the time $1/(2\pi c \times 750\ \text{cm}^{-1}) = 7.1$ fs. A molecule that leaves such a pass is gone in some tens of femtoseconds. That is why no one keeps it in a bottle.
:::

## Read the list {#sec:sad-read-the-list}

Now you can judge what a program has found. Take the output, look at the *first* number of the list, and count how many have a minus.

- *No minus.* A valley. Good for a molecule, bad if you were looking for a pass.
- *One minus, and large.* A pass. Of what, you do not know yet. That is the work of @sec:sad-three-proofs.
- *Two or more.* The top of something. From here the ground falls in two directions, so a lower way over the ridge is near.
- *One minus, and small, like 15i.* Be careful. In a soft direction the ground is nearly flat, and small errors of the sum can turn the sign around. It may be a valley.

A list also has to have the right length: $3N - 6$ numbers, or $3N - 5$ for atoms on a straight line. Some programs print the six numbers of the shifts and turns too, and these should lie near zero.

::: check chk:sad-lists
1. Look at @fig:sad-check-lists. Which list belongs to a valley, which one to a pass, and which one to neither?
2. One of the four lists is too short. How do you see it?
3. A program prints −1200 in a list. Somebody says, "This bond vibrates backwards." What do you answer?
4. Two passes have the same curvature below zero. In the first a hydrogen atom moves, and in the second a chlorine atom. Which one has the larger number in front of the i?
:::

::: figure fig:sad-check-lists {fig=q2-05-check-read-the-list width=1}
Four lists of wavenumbers in cm⁻¹, each for a molecule of four atoms that do not lie on a line. The lists are invented.
:::

## Not the highest place {#sec:sad-not-the-highest}

Many people carry a picture of the pass in their heads that comes from the usual drawing: a line, a hill on it, and a mark on the top. In this drawing the pass is the highest place there is. On the land it is not so. Look at the ground around the high pass of the test surface (@fig:sad-highest).

::: figure fig:sad-highest {fig=q2-05-highest-is-not-the-pass width=1}
The ground around the high pass of the test surface. Red is higher than the pass and blue is lower. The black line is the lowest way from the left valley to the middle one, and the dashed line is a hiker who takes the straight way.
:::

Walk once around it on a circle of radius 0.2. On nearly half of the circle, 46 %, the ground is *higher* than the pass, by up to 11 units. The rest is lower. A pass is not a tower. It is a gate in a wall.

Then why does it matter so much, if so many places are higher? Because of the word *lowest*. You want to go from one valley to the other, and you may choose your way. Each way has a highest place. Among all ways there is one whose highest place is as low as it can be, and that place is the pass. A river that rises behind the wall would flow over just there.

::: misconception mis:sad-highest (The pass is the highest point)
"The transition state has the highest energy of all shapes in the reaction." The idea comes from the profile, the line with one hill. It is true for the one way that is drawn. The straight way from the left valley to the middle one climbs to +3.4, and the pass has −40.7 (@fig:sad-highest). A molecule can go over higher places too, and some do. But most have little energy to spare, and they go where the ground is low. So look at the ground around it and not at the line (@sec:sad-not-the-highest). We found no study that counts how many learners hold this idea.
:::

::: example ex:sad-heights (How high is it from here?)
*The valleys of the test surface have the heights −146.70 (left), −80.77 (middle) and −108.17 (right). The passes have −40.66 and −72.25. How much does a walker have to climb?*

*From the left valley to the middle one.* The gate is the high pass: $-40.66 - (-146.70) = 106.04$.

*And back.* $-40.66 - (-80.77) = 40.11$. The same pass, and less than half of the climb.

*From the middle valley to the right one.* The gate is the low pass: $-72.25 - (-80.77) = 8.52$, and back $-72.25 - (-108.17) = 35.92$.

*Compare.* A pass has one height on the map and two heights for the people who cross it. "The barrier" is not a property of the pass by itself. Say from which valley.
:::

The middle valley is a strange home. On one side its wall is 40 high and on the other side only 8.5. A ball that has come over the high pass will not stay there for long. Keep this in mind for @sec:sad-another-valley.
