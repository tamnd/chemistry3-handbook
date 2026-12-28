---
title: How Things Fail
---

::: figure fig:tir-opening-log-book {fig=m3-13-opening-log-book width=1}
The log book of an invented ride. Eleven years have the same line, and the twelfth has another one.
:::

At a fairground stands a ride with one thick axle of steel. We made this ride up, but its story has happened many times. The owner is careful. The seats are never loaded with more than half of what the axle can bear. Each spring somebody walks round it, taps, looks, and writes a line into a book: *looked at, nothing found*. The same line stands there for eleven years.

In the twelfth year, on a quiet morning with half the seats empty, the axle breaks. Nobody is on the ride, and nobody is hurt. The owner opens the book and does not understand. The load was no higher than on any other day. *What did the book not ask?*

It asked how *large* the load was. It never asked how *often* it came.

::: figure fig:tir-three-views-tired-metal {fig=m3-13-three-views-tired-metal width=1}
A tired axle in three views. The hand sees a shaft. Inside, a crack goes a little further with each turn. The curve counts the turns.
:::

Here is the same story in numbers, and these are measured. A flat bar of a good aluminium alloy bears 503 MPa when somebody pulls it once. Pull and push it with 172 MPa, a third of that, and it holds. It also holds the second time, and the thousandth. After about 1.2 million times it breaks in two [@grover1951]. Shortly before, you could still have hung a heavy weight on it.

Chapter 4 asked what a part can bear *once*. This chapter adds the word that was missing there, and the word is *time*. Some things fail after many loads. Some fail under one load that never goes away. And some change inside while nobody touches them.

## Goals

After this chapter you can:

- sort a broken part into one of five families, from its history and its face;
- read a curve of lives, and say what its scatter means for a promise;
- compute how long a crack may become, and plan when somebody has to look for it;
- decide with one number whether a material is "hot", even in the snow;
- say what a test in an oven tells about ten years, and what it hides;
- choose between a part that leaves early, a part that is watched, and a part that has a helper.

## Are you ready?

1. A rod with a cross section of 100 mm² carries 20 kN. How large is the stress?
2. A crack in a sheet becomes four times as long. How does the stress change that the sheet can bear?
3. On an axis with powers of ten, how far apart are 1,000 and 1,000,000, and where does 30,000 lie?
4. A reaction has an activation energy of 50 kJ/mol. About how much faster does it go at 35 °C than at 25 °C: 10 percent, twice, or ten times?

Compare. In question 1 it is 200 MPa. In question 2 the stress halves. In question 3 they are three steps apart, and 30,000 lies about half a step above 10,000. In question 4 it is about twice. Read the box for each one that did not come easily.

> **Stress and strength.** The stress is the force divided by the area (@def:tou-stress). The tensile strength is the highest stress that a bar bears in *one* slow pull (@def:tou-tensile-strength).

> **A crack and its limit.** A crack with the half length $a$ under a stress $\sigma$ is loaded with $K = \sigma\sqrt{\pi a}$. It runs when $K$ reaches the fracture toughness $K_\mathrm{Ic}$ of the material (@def:tou-fracture-toughness).

> **Paper with powers of ten.** From 1,000 to 10,000 is as far as from 10,000 to 100,000. The place of a number is its logarithm. The logarithm of 30,000 is 4.48.

> **Heat makes reactions fast.** The rate goes with $\mathrm{e}^{-E_\mathrm{a}/RT}$, and $E_\mathrm{a}$ is the activation energy (@law:fas-arrhenius). For two temperatures there is a short form (@der:fas-arrhenius-two-point).

## Where this chapter stands

Chapter 1 drew four corners, and the last one was the *performance* of a part (@def:phn-four-corners). It left one question about it open: *how long does the part live?* This chapter answers it, with a number of loads, a number of hours or a number of years. Chapter 4 gave us the stress, the corner and the crack. We take them along and let the clock run. How a metal rusts is the subject of Volume P2, Chapter 12, and we only point to it. Why a pane of glass breaks today and its twin next year is a question of statistics for Volume M7. Which chains in a plastic break first belongs to Volume M9. Chapter 14 asks what two more years of life are worth.

One line stands above the whole chapter. *It explains why things fail. It does not check a thing for you.* A bicycle, a ladder, a car, a climbing rope or a swing is checked by a person who has learnt it. A part with a crack that carries a person is no longer used, however small the crack looks.

## Predict

A bar of the aluminium alloy lives for a certain number of loads. Now each load gets 10 percent smaller, and nothing else changes. How much longer does the bar live?

- 10 percent longer, for the load is 10 percent smaller
- about twice as long
- about ten times as long

Write down your choice and one reason. In @sec:tir-ten-percent the bars answer for you, and in @lab:tir-bars-that-tired you find the number yourself.
