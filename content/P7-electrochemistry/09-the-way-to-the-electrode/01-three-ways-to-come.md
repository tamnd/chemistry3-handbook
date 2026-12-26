---
title: Three ways to come
---

Let us take the promise of Chapter 7 at its word. An electrode has an exchange current of 0.01 mA/cm². You push it 0.6 V away from rest. How large is the current?

## The metal is hungry {#sec:way-hungry}

@law:btv-butler-volmer with $\alpha = 0.5$ says $0.01\times\mathrm{e}^{0.3\times38.92}$, which is about 1200 mA for each square centimetre. Let the partner in the liquid give one electron, and let there be 1 mmol/L of it. For 1.2 A the metal needs $1.2/96{,}485 = 1.2\times10^{-5}$ mol of partner in each second. That is all the partner in a layer of water 12 cm thick, and it has to arrive anew in every second.

It does not arrive. So the promise breaks, and it breaks at the partner and not at the metal. The equation of Chapter 7 has the concentration *at the metal* inside its exchange current. When this concentration falls to zero, no voltage helps.

What decides the current is now: how fast do new partners come?

::: figure fig:way-three-ways {fig=p7-09-three-ways width=1}
An electrode that uses up its partner, in three views. You see a plate in a glass, and nothing special beside it. The particles: near the metal the partner is rare, far away it is common. The symbols: the concentration rises from zero at the metal to its value in the glass. Sizes are not to scale.
:::

## Walk, pull and flow {#sec:way-walk-pull-flow}

A particle can come to the metal in three ways.

- **It walks.** Each particle makes random steps. Where many stand on one side and few on the other, more steps lead from the full side to the empty one. This is [[diffusion>]].
- **It is pulled.** An ion in an electric field drifts, as in Chapter 1. Books call this *migration*.
- **It flows.** The water itself moves and takes everything with it. Books call this *convection*.

All three can work at the same time, and their streams add up. Let $J$ be the amount that crosses one square metre in one second. For a kind of ion B along one line,
$$ J = -D\frac{\mathrm{d}c}{\mathrm{d}x} \;\mp\; u_\mathrm{B}\,c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x} \;+\; c\,v. $$ {#eq:way-three-ways}
The first term is the walk, with the [[diffusion>]] coefficient $D$. The second is the pull, with the mobility $u_\mathrm{B}$ of @def:mob-mobility; the upper sign is for a plus ion and the lower for a minus ion. The third is the flow, with the speed $v$ of the water.

::: example ex:way-one-second (How far in one second?)
An ion has $D = \qty{7e-10}{m^2/s}$. It is in 0.1 mol/L potassium chloride at 25 °C, which carries 1 mA/cm². How far does it get in one second by its walk, by the pull, and in water that a spoon moves with 1 cm/s?

*Walk.* Along one line the typical way is $\sqrt{2Dt} = \sqrt{1.4\times10^{-9}} = 3.7\times10^{-5}$ m, so 37 µm.

*Pull.* The liquid has a conductivity of 1.28 S/m [@shreiner2004]. The field is $E = j/\kappa = 10/1.28 = 7.8$ V/m. The mobility is $u = DF/RT = \qty{2.7e-8}{m^2/(V s)}$ (@der:mob-einstein). So the drift is $2.7\times10^{-8}\times7.8 = 2.1\times10^{-7}$ m, or 0.2 µm.

*Flow.* One centimetre, 10,000 µm.

*Compare.* 37 to 0.2 to 10,000. After 100 seconds the walk is only ten times longer, 0.37 mm. The other two are a hundred times longer.
:::

The flow wins by far. Then why do we speak of walking at all? Because water sticks to a solid wall. The layer that touches the metal does not move, and the next layers move slowly. Flow brings the partner *near* the metal, but it cannot bring it to the metal. *The last piece of the way is always a walk.*

## A crowd that takes the field away {#sec:way-extra-salt}

A field pulls only ions, and it pulls all of them. This gives us a trick. Suppose that we want to see the walk of silver ions and no pull. We add a lot of a salt that does not react.

::: example ex:way-silver-in-a-crowd (Silver among strangers)
A solution has 1 mmol/L of silver nitrate and 100 mmol/L of potassium nitrate at 25 °C. Which part of the current far away from the metal do the silver ions carry?

*Shares.* The share of an ion goes with $c_\mathrm{B}\lambda_\mathrm{B}$ (@def:mob-transport-number). In units of $10^{-4}$ S m²/mol the bricks are 63.5 for $\ce{Ag+}$, 74.5 for $\ce{K+}$ and 70.6 for $\ce{NO3-}$ [@fowle1920].

*Sum.* Silver has $1\times63.5$, potassium $100\times74.5$ and nitrate $101\times70.6$. Together that is 14,644.

*Result.* $63.5/14{,}644 = 0.43$ percent. Without the potassium nitrate it would be $63.5/(63.5 + 70.6) = 47$ percent.
:::

::: figure fig:way-extra-salt-takes-the-field {fig=p7-09-extra-salt-takes-the-field width=1}
Left: silver nitrate only. The silver ions carry about half of the current, and the field is strong. Right: with a hundred times as much potassium nitrate the strangers carry nearly all, and the field is weak. The numbers of the drawn ions are not to scale.
:::

Now look at the metal. There only silver takes electrons, so there *all* of the current is silver. Far away silver carries less than half a percent of it. The rest of the silver that the metal needs has to walk. So with much extra salt we may forget the second term of @eq:way-three-ways. Books call the extra salt a *supporting electrolyte*. It supports nothing. It takes the field on itself.

And without any extra salt? Then the pull helps the walk, and near a metal that eats silver the two are exactly equally strong. The largest current is twice as large. @exr:way-no-extra-salt derives this factor of two.

So the plan for the next pages is simple. We add salt, and the pull is gone. We keep the liquid still, and the flow is gone. What remains is a crowd that walks at random. Can one compute what a random crowd does?

::: figure fig:way-check-which-way {fig=p7-09-check-which-way width=1}
For question 1. Five situations. For each you name the way, or the ways, on which most of the partner comes.
:::

::: check chk:three-ways-to-come
1. Fill the empty column of @fig:way-check-which-way.
2. You double the time. By which factor does the way of the walk grow, and by which factor the way of the pull?
3. A friend says: "With extra potassium nitrate the silver ions no longer carry the current, so silver cannot be deposited." What is right, and what is wrong?
4. Somebody uses extra salt in a solution of sugar, and the sugar reacts at the metal. Does the extra salt change the way of the sugar?
:::
