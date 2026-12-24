---
title: A second book
---

A shop has two books. One says how many boxes came in and went out. The other one says how much money. Each box appears in both books, and still nobody mixes them up. You do the same now with a stream: so many kilograms, and so many kilojoules in each of them.

::: figure fig:enf-look-here-first {fig=t1-08-look-here-first width=1}
Look here first. The box and its line are as before. Each stream has two labels now, and a red wavy arrow crosses the line that has no kilograms at all.
:::

## Four ways across the line {#sec:enf-four-ways}

How can energy get into a box? Think of a machine that warms milk. Milk flows in, and it brings energy with it, because it is not at absolute zero. The wall is hot, and heat goes through it. A stirrer turns, and its shaft comes in through the lid. A cable feeds a small heater inside.

::: figure fig:enf-what-carries-energy {fig=t1-08-what-carries-energy width=1}
Stream, wall, shaft, cable. Only the first way brings kilograms with it. The other three stand in the second book and not in the first one.
:::

These are all the ways there are in this volume (@fig:enf-what-carries-energy):

- **A stream** carries energy with its mass.
- **Through a wall** goes *heat*, when one side is hotter than the other. Its sign is $\dot Q$.
- **Through a shaft** goes *work*, when something turns or pushes.
- **Through a cable** goes electrical work. We put it together with the work of the shaft, and the sign for both is $\dot W_\mathrm{s}$.

The dot means "in each second", as it did for the flow of mass. A kilojoule in each second is a kilowatt.

One rule for the signs keeps you out of trouble: *what goes into the box counts as positive*. A radiator that warms a room gives heat away, so for the radiator $\dot Q$ is below zero. A turbine gives work away, so its $\dot W_\mathrm{s}$ is below zero.

::: definition def:enf-energy-balance (Energy balance) {lean="none: it names an account of a real box"}
Draw a closed line and choose a time. The energy that crosses the line inwards, minus the energy that crosses it outwards, is the energy that is stored inside. This account is the *energy balance* of the box. When nothing inside changes with time, as much energy goes out as comes in.
:::

Compare this with the account of one substance in Chapter 3. That one had four terms: in, out, made and used up. Here two of them are missing. Why? Because nobody has ever seen energy being made or used up. It changes its form and its place, and the sum stays. You know this as the first law. For the accountant it is a present: the second book is *shorter* than the first one.

::: figure fig:enf-two-books {fig=t1-08-two-books width=1}
One box, two books. In the left one stand kilograms, in the right one kilojoules. Each stream has a row in both. The heat through the wall has a row only in the right one.
:::

## The price of getting in {#sec:enf-pushing}

There is one thing that is easy to miss. A kilogram of water does not simply appear inside the box. The water behind it has to *push* it over the line, against the pressure that is there. Pushing over a distance is work. Who pays for it, and where does it stand in the book?

::: figure fig:enf-pushing-in-pushing-out {fig=t1-08-pushing-in-pushing-out width=1}
A piece of water is pushed over the line. The force is the pressure times the area, and the way is the length of the piece. Together that is pressure times volume.
:::

Look at the piece of water in @fig:enf-pushing-in-pushing-out. It fills the pipe over a length $l$, and the pipe has the area $A$. The force on it is $pA$, so the work is $pA \times l$. But $A \times l$ is the volume of the piece. So the work of pushing is $pV$, or for one kilogram $pv$, where $v$ is the volume of one kilogram.

How much is that? One kilogram of water at 1 bar has a volume of one litre:
$$ \qty{100}{kPa} \times \qty{0.0010}{m^3} = \qty{0.10}{kJ} . $$
That is next to nothing. One kilogram of steam at 100 °C fills 1.672 m³ at 101.4 kPa:
$$ \qty{101.4}{kPa} \times \qty{1.672}{m^3} = \qty{169.6}{kJ} . $$
That is no small thing any more. A kilogram of steam brings 170 kJ of pushing with it, beside everything that its molecules have.

Do you now have to add this work for each stream, each time? No. Somebody has done it for you, long ago. The energy that a kilogram has in itself, *plus* its work of pushing, is just its enthalpy:
$$ h = u + pv . $$ {#eq:enf-h-is-u-plus-pv}
Here $u$ is the inner energy of one kilogram. The tables of steam list $h$ and not $u$, because engineers count streams. So the pushing is paid as soon as you use $h$ for a stream.

## The account of a steady box {#sec:enf-steady-account}

Now write down all that crosses the line of a steady box. In come the streams with their $\dot m h$, the heat and the work. Out go the other streams with their $\dot m h$. Nothing is stored. So in is out:
$$ \sum_\mathrm{in} \dot m h + \dot Q + \dot W_\mathrm{s} = \sum_\mathrm{out} \dot m h . $$
If you bring the streams to one side, you get the line that the rest of this chapter lives on.

::: theorem thm:enf-flow (The energy balance of a steady flow) {lean="none: it is a law of nature for a real box, and the page gives its derivation"}
A box has streams that go in and out, and nothing inside changes with time. Differences of height and of speed are left out. Then
$$ \dot Q + \dot W_\mathrm{s} = \sum_\mathrm{out} \dot m h - \sum_\mathrm{in} \dot m h . $$ {#eq:enf-flow}
Heat and work are positive when they go into the box.
:::

In words: *what you put in through the wall, the shaft and the cable is what the streams have more when they leave*. The product $\dot m h$ has a sign of its own, $\dot H$. It is the energy that a stream carries, in kilowatts.

You can test the line with a case that you know. A heater without a shaft warms one stream, so what goes in goes out: $\dot m_1 = \dot m_2 = \dot m$. Then @eq:enf-flow says $\dot Q = \dot m\,(h_2 - h_1)$. That is the old rule "heat is mass times heat capacity times rise of temperature", in a coat that also fits steam.

## What we have left out {#sec:enf-small-terms}

A stream that comes from a hill has fallen. A stream in a narrow pipe is fast. Both have to do with energy, and both are missing in @eq:enf-flow. Is that allowed? Do not believe it, compute it.

::: example ex:enf-small-terms (A hundred metres and one kelvin)
*The question.* Which is worth more for one kilogram of water: a fall of 100 m, a speed of 40 m/s, or one kelvin?

*Height.* One kilogram that falls by 100 m gives $gz$:
$$ \qty{9.81}{m/s^2} \times \qty{100}{m} = \qty{981}{J/kg} = \qty{0.98}{kJ/kg} . $$

*Speed.* At 40 m/s, faster than a car on most roads, one kilogram has $\frac{1}{2}c^2$, with $c$ for the speed:
$$ \tfrac{1}{2} \times (\qty{40}{m/s})^2 = \qty{800}{J/kg} = \qty{0.80}{kJ/kg} . $$

*One kelvin* in water is worth 4.18 kJ/kg.

*Answer.* The whole fall of 100 m would warm the water by $0.98/4.18 = 0.23$ K. The speed is worth 0.19 K.
:::

::: figure fig:enf-small-terms {fig=t1-08-small-terms width=1}
Height, speed and heat for one kilogram, on one axis. The bar for water that turns into steam would be 540 times as long as the bar for one kelvin.
:::

In a plant pipes are some ten metres high, and water moves at one or two metres in a second. So height and speed are lost beside a single kelvin (@fig:enf-small-terms), and we leave them out. But look at *why* we may do it: because in our boxes something gets hot or boils. A turbine at the foot of a dam heats nothing. There the fall is the whole account, and a person who leaves it out has nothing left.

::: remark rem:enf-no-direction (What the account does not say)
A cold stream and a hot stream meet at a wall. The account closes when 100 kW go from hot to cold. It closes equally well when 100 kW go from cold to hot, so that the cold water gets colder and the hot water hotter. Nobody has ever seen the second case. The balance *forbids* only what does not add up. It does not say which of the allowed things happens. For this you need a second law, and Volume P3 has it.
:::

::: figure fig:enf-check-which-terms {fig=t1-08-check-which-terms width=1}
Check question. Four boxes: a pump with its motor, a radiator, a valve, and a heater with a cable that warms water while it flows through. The line goes round each one. Which terms are zero?
:::

::: check chk:enf-second-book
1. Answer the question of @fig:enf-check-which-terms. For the terms that are not zero, say whether they are above or below zero.
2. In the account of one substance there was a term *made*. Why is there none in the account of energy?
3. A friend writes $\dot Q + \dot W_\mathrm{s} + pV = \sum_\mathrm{out}\dot m h - \sum_\mathrm{in}\dot m h$, "because the stream has to be pushed in". What do you say?
4. Water falls from a lake into a valley 230 m below and lands in a pool. How much warmer is the pool at most?
:::
