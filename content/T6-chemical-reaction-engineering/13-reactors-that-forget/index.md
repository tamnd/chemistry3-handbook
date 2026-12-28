---
title: Reactors that Forget
---

::: figure fig:fgt-opening-first-week-and-day-hundred {fig=t6-13-opening-first-week-and-day-hundred width=1}
One plant on two days. The feed, the flow and the temperature are the same. In the first week 95 of 100 molecules react, on day 100 only 78. The numbers are invented.
:::

A plant starts up on a Monday, with a fresh filling of catalyst. In the first week 95 percent of the feed reacts. Nobody touches it after that. The same feed runs in at the same speed and at the same temperature. On day 100 the laboratory reports 78 percent (@fig:fgt-opening-first-week-and-day-hundred).

In another town a tank stands full of living cells. They make something useful, and all is well. Then somebody turns the flow up a little, to make more of it. For an hour one sees nothing. Some days later the tank is clear. There is not a cell left in it.

*Each reactor of this book was the same tomorrow as today. What if it is not?* For twelve chapters we wrote $k$, and we took it for a number that stays. But $k$ belongs to a catalyst, or to a crowd of cells, or to a beam of light. A catalyst grows old. Cells grow in number, and they can be carried off. Light gets weaker on its way through the liquid. In each case the vessel *changes the thing that does the work*.

The difficulty is that two times run in one vessel. A molecule is inside for seconds. The change takes days or months. As long as you keep the two apart in your head, all that you learned remains useful.

::: figure fig:fgt-three-views-old-catalyst {fig=t6-13-three-views-old-catalyst width=1}
An old catalyst in three views. What you see is a lower number on a sheet of paper. What happened is that places on the metal are covered or gone.
:::

> **A page to read, not to try.** The plants of this chapter are models with invented numbers. The cells are cells on paper: *no culture is grown at home*, because nobody can see which kind of cell has settled in a warm soup, and some kinds make people ill. We name no species, and we say of none how it is grown. The lamp of Section 13.6 is a sum. Lamps for chemistry often give ultraviolet light, which harms eyes and skin, so none is used at home. The labs need paper, a pencil, a calculator and forty counters of card.

## Goals

After this chapter you can:

- compute the conversion of a plant whose catalyst grows old;
- tell three deaths of a catalyst apart, by its history and by a profile along the bed;
- choose what to do about it: warmer, more, in turn, in a circle, or a cleaner feed;
- find the flow at which cells are washed out of a tank, and the flow that makes most;
- say what a tank does to the lengths of long chains;
- say how deep light goes into a liquid, and what follows for the vessel.

## Are you ready?

1. A tube has $k\tau = 3.0$, with a reaction of first order. What is its conversion? What would a tank with the same $k\tau$ give?
2. In a bead the reach of the reaction is much smaller than the bead. How does the share of the bead that works change when $k$ falls to a quarter?
3. Of the light that enters a cell, 10 percent comes out. What is the absorbance? What is it if the cell is twice as long?

Compare. In question 1 the tube gives $1 - e^{-3} = 0.95$, and the tank $3/(1+3) = 0.75$. In question 2 the reach is $\sqrt{D_\mathrm{eff}/k}$, so it doubles, and twice as much of the bead works. In question 3 it is 1.0, and then 2.0. The boxes help where a question was hard.

> **Tube and tank.** For a first order the tube gives $X = 1 - e^{-k\tau}$ (@eq:tnk-tube-first), and the tank $X = k\tau/(1+k\tau)$ (@eq:tnk-tank-first). The product $k\tau$ says how many chances to react a molecule gets during its stay (@sec:tnk-chances).

> **Half-life.** Some things lose the same share in the same time, over and over. The time for one half is the half-life. The law is $e^{-kt}$ with $k = \ln 2/t_{1/2}$.

> **Growth.** Each cell becomes two after a certain time. So a crowd that has enough food grows by the same share in each hour. This share is its *specific growth rate* $\mu$, in 1/h. A crowd that doubles in 2 h has $\mu = \ln 2/2 = 0.35$ 1/h.

> **Light in a liquid.** Each millimetre takes the same share of the light that reaches it. The absorbance is $A = \varepsilon\,c\,b$, and the share that comes through is $10^{-A}$ (@eq:bee-beer-lambert).

## Where this chapter stands

Chapter 9 asked how deep a reaction goes into a grain. Chapter 11 let grains fly in a circle, because they turn black in seconds. Chapter 12 ended with cells that need air. All three come back here. Why metals make bonds easy to break is the matter of Volumes T5 and P8. How cells work is told in Volume B1, and how they became a trade in Volume T13.

This is also the last chapter of the volume. After it comes no new kind of vessel, but one more question for each vessel that you know: *what will it do in a year?*

## Predict

Cells in a tank double every hour and a half, as long as they have enough food. Fresh soup runs in all the time, and as much runs out, cells included. In one hour a third of the content of the tank is replaced. Do the cells stay?

- No. Each hour a third is carried off, so in the end none is left.
- Yes. They grow faster than they are carried off.
- Their number stays exactly as it was at the start.
- It depends on how many there were at the start.

Choose one, and write down a reason. @sec:fgt-stay-or-go has the answer.
