---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Unless a problem says otherwise, the vessels are ideal, they keep one temperature, and the stream keeps its volume. All numbers without a source are invented.

## First steps

::: exercise exr:tnk-one-and-four {level=1 kind=computation}
A dye fades with first order. The feed has 0.20 mol/L.

- *(a)* Compute the conversion of a tank and of a tube for $k\tau = 1$.
- *(b)* Do it again for $k\tau = 4$.
- *(c)* How much dye is in one litre at each outlet, for $k\tau = 4$?
- *(d)* A buyer looks only at what is left over. By which factor does the tube beat the tank for $k\tau = 4$?
:::

::: exercise exr:tnk-batch-for-a-tube {level=1 kind=context}
A red dye fades in light. In a flask under a lamp 70 percent of it are gone after 12 minutes. A small works wants the same with a stream of 3 L/min, for a show in a museum.

- *(a)* How many litres must an ideal tube have?
- *(b)* May the works use the 12 minutes for a stirred tank? What if the reaction is of first order?
- *(c)* Name three things that must be the same in the flask and in the tube, so that the number may be used.
- *(d)* Somebody buys a tube of the right length, but twice as wide. What happens to the time, and what to the product?
:::

::: exercise exr:tnk-units {level=1 kind=derivation}
- *(a)* Write the unit of $k$ for a reaction of order zero, one and two, with moles, litres and minutes.
- *(b)* Show that $\mathrm{Da} = k c_0^{\,n-1}\tau$ for a reaction of order $n$, and that it has no unit in all three cases.
- *(c)* A student writes: "The reaction is of second order, and $k\tau = \qty{3}{L/mol}$." Is something wrong? What is missing before he can say how far the reaction goes?
:::

::: exercise exr:tnk-read-the-chances {level=1 kind=data views=true}
Use @fig:tnk-tank-and-tube.

- *Curve:* read how many chances a tank and a tube need for 60 percent. Then find the place where the gap between the curves is widest.
- *Symbols:* compute the two numbers for 60 percent. Show that the gap is widest where $\mathrm{e}^{-k\tau} = 1/(1+k\tau)^2$, and test your place from the curve with it.
- *Particles:* draw ten circles for the outlet of the tank and ten for the outlet of the tube, both at $k\tau = 1$. Fill those that are still A.
:::

## Two ideas at once

::: exercise exr:tnk-second-order-at-eighty {level=2 kind=computation}
Two A join to one molecule in a solvent. The rate at which A disappears is $kc^2$ with $k = \qty{0.50}{L/(mol.min)}$. The feed has 0.40 mol/L of A and runs at 2.0 L/min. We want 80 percent.

- *(a)* How many litres must a tank have, and how many a tube?
- *(b)* What do they need if the feed is twice as rich? How much A reacts in a minute then?
- *(c)* Somebody has only a tank with the volume of the tube of *(a)*. How far does it go?
:::

::: figure fig:tnk-problem-three-curves {fig=t6-01-problem-three-curves width=1}
Three reactions with the same rate at the start. One has the order one half, one the order one, and one the order two.
:::

::: exercise exr:tnk-three-curves {level=2 kind=data}
Look at @fig:tnk-problem-three-curves.

- *(a)* Which letter belongs to which order? Give a reason that needs only one point of each curve.
- *(b)* Read the size of a tank for 60 percent from each curve.
- *(c)* Compute the size of a tube for the same three. The sum for the order one half is $2\bigl(1-\sqrt{1-X}\bigr)$.
- *(d)* For which order does the shape of the vessel matter least? Say in words why.
- *(e)* At which space time does a tube of order one half finish completely? Does the tank of the same order ever finish?
:::

::: exercise exr:tnk-five-slices {level=2 kind=computation views=true}
A tube has a reaction of second order with $\mathrm{Da} = kc_0\tau = 2$. Cut it into five slices of 0.4.

- *Symbols:* with the rate at the start of a slice, the share $s$ becomes $s - 0.4s^2$. What does it become with the rate at the end?
- *Curve:* compute both rows of a table and draw them with the true curve $s = 1/(1+\mathrm{Da})$. Where does the true end lie between your two ends?
- *Particles:* begin with 100 A in the first slice. How many have reacted after each slice in the first row? Why do these numbers get smaller faster than for first order?
- *(d)* How can you see from nothing but the two rows that five slices are too few?
:::

::: exercise exr:tnk-washing-up {level=2 kind=estimation}
A batch needs time that no formula has: it is emptied, washed and filled. Take one hour for it. The reaction is of first order with $k = \qty{1.0}{h^{-1}}$, and we want 90 percent.

- *(a)* How long is one round from filling to filling?
- *(b)* How many times the volume of a tube must the batch have, to make the same product in a day?
- *(c)* And how does it stand against one stirred tank?
- *(d)* Now the reaction is slow, with $k = \qty{0.05}{h^{-1}}$. What do you find? Write a rule of one sentence.
- *(e)* For $k = \qty{1.0}{h^{-1}}$, at which conversion are the batch and the stirred tank equally large?
:::

::: exercise exr:tnk-lake-that-clears {level=2 kind=data}
Lake Erie holds 484 km³ of water, and its water is replaced in 2.6 years. Lake Superior holds 12,100 km³ and needs 191 years [@epagreatlakes2026]. A stream brings a harmless dye into both. Light and small living things break it down with first order, and half of it is gone after one year.

- *(a)* Which volume flow leaves each lake in a year?
- *(b)* Take both lakes as stirred tanks. Which share of the dye is broken down before it can leave?
- *(c)* A river carries the same dye to the sea in three days. How much is broken down on the way?
- *(d)* In which of the three does it matter whether we take a tank or a tube? Use @fig:tnk-tank-and-tube.
- *(e)* Name two reasons why the number for Lake Superior can be wrong.
:::

::: exercise exr:tnk-stir-harder {level=2 kind=context}
*Check a sentence.* A salesman of stirrers has a page with these five sentences. The page is invented.

"(1) Your tank stops at 80 percent, because at the edge there is liquid that never reacts. (2) Our stirrer mixes better, so the reaction goes to the end. (3) In a well mixed tank the outlet has the same mixture as the middle. (4) If you want 90 percent with the old flow, a tank of twice the size will do. (5) Or take two tanks, one behind the other."

- *(a)* Say for each sentence whether it is right, wrong or half right, for a reaction of first order in a tank that is well mixed already.
- *(b)* For which tank would the salesman have a point?
- *(c)* Compute sentence 5: two tanks, each with the size of the old one.
:::

## An evening each

::: exercise exr:tnk-order-zero {level=3 kind=derivation views=true}
A reaction of order zero has the same rate $k$, as long as there is any A.

- *Symbols:* derive the space time of a tank and of a tube for the conversion $X$, and show that they are equal.
- *Curve:* draw $c_0/r$ against $X$ with both areas. What happens to the curve at $X = 1$?
- *Particles:* a surface has ten places, and each place changes one molecule in a second. A thousand A are in the water around it. Why does it not matter to the surface whether the water is mixed?
- *(d)* A tube and a tank both have twice the space time that is needed for $X = 1$. What do you find along the tube, and what in the tank?
- *(e)* No real reaction can keep this up to the last molecule. What happens to the surface when 5 A are left, and which vessel will feel it first?
:::

::: exercise exr:tnk-best-cut {level=3 kind=derivation}
A meets B and becomes B, with $r = kc_\mathrm{A}c_\mathrm{B}$. Together they have the concentration $C$. The feed has the share $b$ of B, and the share $1-b$ of A.

- *(a)* Show that $\frac{c_0}{r} = \frac{1}{kC}\cdot\frac{1}{(1-X)\bigl(b + (1-b)X\bigr)}$.
- *(b)* Where is the bottom of the valley? Show that A and B have the same concentration there.
- *(c)* Compute the place for $b = 0.01$ and for $b = 0.1$, and compare with @fig:tnk-place-the-cut and with curve 2 of @fig:tnk-lab-squares.
- *(d)* From which $b$ on is the tank no longer needed? Say in words what you do when you pour so much B into the feed.
- *(e)* Compute the tank with the tube behind it, for $b = 0.1$ and 90 percent. How much does it save against one tube? Compare with $b = 0.01$.
:::

::: exercise exr:tnk-negative-order {level=3 kind=derivation}
Somebody measures between 0 and 60 percent conversion and finds that $r = k/c$. The less A, the faster it goes.

- *(a)* Show that a tank needs $\tau = (c_0^2/k)\,X(1-X)$ and a tube $\tau = (c_0^2/k)\,\bigl(X - X^2/2\bigr)$. Which one is smaller?
- *(b)* Draw the space time of the tank against $X$, from 0 to 1. Something strange happens above 50 percent. What?
- *(c)* A tank has $\tau = 0.21\,c_0^2/k$. Which conversions fit the equation?
- *(d)* The law cannot be true down to the last molecule. Why not? Take $r = kc/(1+Kc)^2$. Show that it looks like the order minus one when $Kc$ is large, and find the place where it turns.
:::

::: exercise exr:tnk-half-inert {level=3 kind=computation}
A gas A becomes 2 B with first order, at one pressure and one temperature. Half of the feed is A, and the other half is a gas that does not react.

- *(a)* How large is $\varepsilon_V$? Compute $k\tau$ of a tube and of a tank for 60 and for 90 percent.
- *(b)* Compare with pure A. Did the inert gas save volume? Think of a plant that must change the same moles of A in an hour.
- *(c)* Another gas gets fewer molecules, with $\varepsilon_V = -0.5$ and also first order. Compute the tube and the tank for 90 percent.
- *(d)* Draw the three tubes of 90 percent, with $\varepsilon_V = 1$, $0$ and $-0.5$, as three pipes of the same width. What would you say to somebody who calculates all gases like water? Use @fig:tnk-gas-time.
:::

::: exercise exr:tnk-three-users {level=3 kind=context}
Three people of one town ask you for a vessel. None of them has more than one page for you.

"*The waterworks.* We have a river that is brown from old leaves. The colour goes with first order. We have 200 m³ in an hour, day and night, and only one part in a hundred of the colour may stay."

"*The soap maker.* I make twelve soaps, each of them twice a month, and 50 L at a time."

"*The farm.* We feed microbes with waste from plants, and they multiply in it. It is a thick mud. The feed has hardly any microbes in it."

- *(a)* Propose one vessel, or two in a row, for each of them. Give one reason with a curve and one without.
- *(b)* How many times larger would the other choice be for the waterworks?
- *(c)* What would happen at the farm in an ideal tube?
- *(d)* Write one question for each of the three. The answer should be able to change your choice.
:::
