---
title: Fick's Law
---

::: figure fig:mfx-opening-two-drops {fig=t2-04-opening-two-drops width=1}
Two drops hang on a leaf, and one is twice as wide as the other. Five pictures, and a clock beside each. When the small drop is gone, the large one has lost a quarter of its surface. The sizes are computed for air of 20 °C with half of the moisture that it could hold.
:::

A drop of water hangs on a leaf at sunrise. How long does it live in dry air?

You could watch it. Beside it hangs a second drop, half as wide. After half an hour the small one is gone, and the large one looks almost as before (@fig:mfx-opening-two-drops). Then the large drop shrinks too, first slowly and in the end fast. The last tenth of a millimetre goes in less than half a minute. Nobody has touched the leaf, and there is no wind.

What holds the water back for so long? In Chapter 1 you saw that water molecules fly at hundreds of metres in a second. The surface of the drop loses molecules all the time. If each of them got away, the drop would be gone in a moment.

::: figure fig:mfx-three-views-evaporation {fig=t2-04-three-views-evaporation width=1}
The same drop in three views: what you see, what the molecules do, and what the curve of the vapour says. The molecules are simulated with a fixed seed.
:::

Most of them do not get away. They fly a tiny way, hit the air, turn, and come back to the water (@fig:mfx-three-views-evaporation). So the drop wears a coat of its own vapour. Only what walks *through this coat* is lost. This chapter computes the coat. Then it does the same for a glass of water, for a gas that goes into a pond, and for a leaf that breathes.

::: figure fig:mfx-look-here-first {fig=t2-04-look-here-first width=1}
Look here first. A layer in which nothing flows, a wet side, a dry side, and one arrow. Nearly everything in this chapter is this picture, bent into another form.
:::

## Goals

After this chapter you can:

- write Fick's law with two parts, one that is carried and one that walks;
- compute what a glass of water loses in a day, and how long a drop lives;
- say when the short form of the law is good enough;
- draw a profile over the boundary of two phases, with a jump at the right place;
- put a resistance on each side of a boundary and say which side holds back.

## Are you ready?

1. A slice of air gets 5 molecules from the left in each second and gives 3 to the right. What happens in it?
2. Air of 20 °C can hold water vapour up to a pressure of 2.34 kPa. The relative humidity is 50 percent. What is the pressure of the vapour?
3. How large is $1/r$ for $r$ = 1, 2 and 4, and between which two of them does it fall faster?

The answers are these. In question 1 two molecules more stay in each second, and the concentration rises. In question 2 it is 1.17 kPa. In question 3 the values are 1, 0.5 and 0.25, and it falls faster between 1 and 2. If two of the three came at once, go on. If not, read the boxes.

> **The slice and the clock.** What goes into a thin slice and does not go out stays inside. This is @eq:stw-slice. If the same flux goes in and out, the profile stays as it is. To cross a distance $L$, a crowd of molecules needs about the time $L^2/2D$ (@sec:stw-clock).

> **Moist air.** Over water the vapour has a pressure that depends only on the temperature. The relative humidity says which share of it the air has (@def:vap-relative-humidity). A pressure $p$ of a gas is the same as a concentration $p/RT$. For water at 20 °C the largest value is $2339/(8.314\times293.15) = 0.960$ mol/m³.

> **Gas in water.** A gas dissolves in water until the two agree. Twice the pressure over the water gives twice the amount in it. This is Henry's law (@law:mix-henry).

## Where this chapter stands

Chapter 1 counted walkers and found Fick's law for a thin mixture that stands still. Newton's law (@law:vsc-newton) is of the same kind for momentum, and Fourier's law (@law:cdc-fourier) for heat. Here molecules come back, and they do two things that heat cannot do. They are themselves the stuff of the gas, so their walk can set the whole gas in motion. And at the boundary of two phases their concentration jumps. Chapter 5 then asks how thick a layer of still air is, when nobody has built one.

## Predict

Two equal glasses of water stand side by side in a quiet room. In the first the water ends 1 cm below the rim, in the second 5 cm below. How much more water does the first glass lose in a day?

- the same
- twice as much
- five times as much
- twenty-five times as much

Write down one answer and one reason. @sec:mfx-two-levels has the solution.
