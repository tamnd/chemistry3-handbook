---
title: Warming up
---

Why does a watched pot never boil? One answer is that you are impatient. The other one is more interesting: some pots *never* boil, however long you wait. And you can say in advance which ones.

## Heat has an account, too {#sec:tim-energy-account}

In @sec:enf-steady-account a flow of energy went into a box, and the same flow came out again. In a kettle this is not so. Energy goes in, little comes out, and the difference stays inside. We see it as temperature.

::: theorem thm:tim-energy (A temperature that changes) {lean="none: the balance of energy for a short time; the text gives the argument, and it rests on nature"}
A box holds the mass $m$ of a liquid with the specific heat $c_p$. It is stirred well and has the temperature $T$ everywhere. Nothing flows in or out, nothing reacts, and nothing boils. The pressure is constant. Then
$$ m\,c_p\,\frac{\mathrm{d}T}{\mathrm{d}t} = \dot Q_\mathrm{in} - \dot Q_\mathrm{out} . $$ {#eq:tim-energy}
:::

*Why?* At constant pressure the heat that a body takes up is the change of its enthalpy, and for a liquid that only gets warmer this is $m\,c_p\,\Delta T$. Take it for a short time, divide by the time, and it stands there. The work of the stirrer is left out. For a spoon in a pot this is right. For a large machine that kneads dough it is not.

Compare it with @eq:tim-content. The content is now a content of heat, and the level is the temperature. $m\,c_p$ says how "wide" the tub is: how much heat you need for one degree.

::: example ex:tim-kettle (How long does the kettle take?)
A kettle has 1.5 kg of water at 15 °C. On its base it says 2200 W. *When does the water boil?*

*First without calculus.* The water needs $1.5 \times 4.19 \times 85 = 534$ kJ. Each second brings 2.2 kJ. So it takes $534/2.2 = 243$ s, or 4 minutes.

*Then the slope:*
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = \frac{\qty{2.2}{kJ/s}}{\qty{1.5}{kg}\times\qty{4.19}{kJ/(kg.K)}} = \qty{0.35}{K/s} . $$
That is one degree in 3 seconds, always the same. The curve is a straight line (@fig:tim-kettle-in-time).

*And a check at home?* A kettle needs a little longer than we calculate. The kettle itself gets warm, too, and some steam flies off before the water boils. If your kettle is *faster* than the sum, then the sum is wrong, or there was less water in it.
:::

::: figure fig:tim-kettle-in-time {fig=t1-10-kettle-in-time width=1}
Above the kettle on its line. Below the pot on a weak plate, once open and once with a lid. The dashed line marks the temperature at which water boils.
:::

## The pot that never boils {#sec:tim-pot}

Now a weak plate. A pot holds the same 1.5 kg of water, and the plate gives it 300 W. The kitchen has 20 °C. A pot without a lid loses heat to the kitchen, and it loses more the hotter it is. We say that it loses 6 W for each degree that it is warmer than the room. This is a round number of ours.

Where does it come to rest? You know how to do this now. At rest out is in:
$$ \qty{6}{W/K} \times (T_\infty - \qty{20}{\degree C}) = \qty{300}{W}, \qquad T_\infty = \qty{70}{\degree C} . $$

*Seventy degrees.* The pot never boils. The plate is on, the water gets heat in each second, and still the thermometer stops. All that comes in goes out into the kitchen again.

And how fast does it get there? In one second the pot loses a fixed *share* of its lead over the kitchen. So here is the old curve again, with a mean time of
$$ \tau = \frac{\qty{1.5}{kg}\times\qty{4190}{J/(kg.K)}}{\qty{6}{W/K}} = \qty{1050}{s} = \qty{17.5}{min} . $$
After 17.5 minutes it is at 52 °C, after 35 minutes at 63 °C and after an hour at 68 °C.

Now put a lid on this pot *in the sum*, and let it lose only 3 W for each degree. The end moves to $20 + 300/3 = 120$ °C. The water never gets to 120 °C. But the curve *aims* there, and on its way it goes through 100 °C, after 56 minutes. Then the water boils. The lid has not brought any heat. It has moved the end.

::: remark rem:tim-real-pot (How honest is this pot?)
Not completely. A real open pot loses heat mostly because water evaporates, and near 100 °C far more evaporates than at 50 °C (Chapter 6). So the 6 W/K are not constant. Near 100 °C the loss grows faster than our straight line. The *question* stays the same: draw the heat that comes in, draw the heat that goes out against the temperature, and look for the crossing.
:::

## A house in a winter night {#sec:tim-house}

People argue about this one at many kitchen tables. Is it worth turning the heating off at night? "No," says one, "in the morning the house needs it all again to get warm." Who is right?

::: example ex:tim-house (Off at night)
Take a house that loses 0.2 kW for each degree. Outside it is 0 °C. If its heating is off, its lead over the outside falls with a mean time of 50 h. These are our round numbers.

*If the heating stays on:* to hold 20 °C the house needs $0.2 \times 20 = 4$ kW, always.

*If it is off for 8 hours:* the temperature falls to $20 \times \mathrm{e}^{-8/50} = 17.0$ °C. In eight hours it has lost only 3 degrees.

*In the morning* the heating gives 8 kW, all it can. At rest that would be 40 °C inside. So the house is on its way from 17 to 40 °C, and it passes 20 °C after
$$ \qty{50}{h} \times \ln\frac{40-\qty{17.0}{}}{40-20} = \qty{6.9}{h} . $$

*The bill:* $6.9 \times 8 = 55$ kWh. With the heating always on it would have been $14.9 \times 4 = 60$ kWh in the same time.

So something is saved, about 7 percent. *Why?* A house that is cooler loses less. The heat that it "needs again" is only the heat that it did not get at night. What is saved is the smaller loss through the walls. But for this the morning is cool for a long time, because this house has a long mean time.
:::

::: figure fig:tim-house-in-a-night {fig=t1-10-house-in-a-night width=1}
The house from the example. The area between the straight line and the curve is what is saved: degrees times hours.
:::

Both people at the table have seen something. One of them looked at the walls, and the other one at the clock. A drawing puts the two on one page.

## A plant wakes up {#sec:tim-start-up}

A factory that runs for a year in the same way is a steady box. But it has to begin at some time. On this day nothing is at rest. Tanks fill, pipes get warm, the first product is not good enough. How long does a start take?

Chapter 5 has many boxes in a row, and the content of the first one must be right before the second one can become right. Take the simplest case, three stirred tanks in a row, each one with a mean time of 20 min. At time zero the good mixture begins to flow into the first tank. When is there 95 percent of it at the end?

| Behind the tank | Mean time up to here, min | 95 percent after, min |
| --------------- | ---: | ---: |
| 1 | 20 | 60 |
| 2 | 40 | 95 |
| 3 | 60 | 126 |

::: figure fig:tim-start-of-a-plant {fig=t1-10-start-of-a-plant width=1}
What comes out behind the first, the second and the third tank. The grey curve belongs to one single tank with the same total volume.
:::

Two things can be seen in @fig:tim-start-of-a-plant. The last tank does almost nothing for the first ten minutes, although everything is in order. If you turn a valve and see no effect, the reason can be simple: it is still on its way. A person who then turns the valve once more has done it twice. Volume T8 builds controllers, and they can make just this mistake.

And three small tanks are ready after 126 min, one large tank with the same volume only after 180. You have seen this with the buckets: steps wash better than one stirred box.

A start is also a time of danger. The report on Texas City quotes a guide for plants: during a start such events are five times as frequent as in normal running [@csbtexascity2007]. The tower of @sec:tim-texas-city was being started. The account in time tells you a reason. In the steady state a wrong idea of the flows is found out soon, because the numbers do not match. During a start they do not match *anyway*, and everybody expects this.

## Heat in, and no way out {#sec:tim-closed}

A last case has no crossing. In @sec:enf-houston there was a heat exchanger in Houston, in 2008. One side of it was closed off by valves, and there was liquid in it. On the other side steam went on heating. In the steady state it had carried away as much heat as came in. Now nothing carried it away.

::: figure fig:tim-closed-exchanger {fig=t1-10-closed-exchanger width=1}
On the left the exchanger with its two flows: in is out. On the right the cold side is closed. The account of heat has an arrow in, no arrow out, and no end.
:::

Look at the account in @fig:tim-closed-exchanger. $\dot Q_\mathrm{in}$ is there, $\dot Q_\mathrm{out}$ is gone. So the temperature has a slope and no place to rest. With the temperature the pressure rises, too, because the liquid wants to expand and has no room. Here *time* is the only thing that stands between "nothing happened" and "too late". This is why every closed piece of a plant that can be heated needs a way out that opens *by itself*. It must not wait for a person who thinks of it.

This is also the reason for a rule in every kitchen: a closed container is never heated.

::: figure fig:tim-check-warming {fig=t1-10-check-warming width=1}
Check question. Three pots on the same kind of plate. The first one is open. The second one has a lid. The third one is open and holds only half as much water. Which curve belongs to which pot?
:::

::: check chk:tim-warming
1. Answer the question of @fig:tim-check-warming.
2. A kettle of 2.2 kW holds only 0.5 kg of water at 15 °C. How long does it take?
3. The pot on the 300 W plate is moved to a colder kitchen with 10 °C. Where does it end now, without a lid?
4. In the house it is 20 °C, and outside it gets 10 degrees colder. How much more power does the house need so that it stays at 20 °C?
:::
