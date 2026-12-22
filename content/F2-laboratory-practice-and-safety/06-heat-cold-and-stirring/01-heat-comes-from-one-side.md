---
title: Heat comes from one side
---

A hot plate has a dial with numbers on it, and the dial says 100. A flask with water stands on the plate. What is the temperature in the flask?

You cannot know. The number belongs to the plate, or to a sensor somewhere under its surface. Between the sensor and the middle of the liquid the heat has to pass through the top of the plate, a thin gap of air, the glass and a layer of water that hardly moves. It only flows if each of these is hotter on one side than on the other. So a flask on a plate does not have one temperature. It has many, and the highest is where you do not look: outside, at the ground. @fig:bat-one-flask-five-temperatures shows five of them.

::: figure fig:bat-one-flask-five-temperatures {fig=f2-06-one-flask-five-temperatures width=1}
Five places of one flask on a bare plate that gives it 300 W. The two numbers for the glass come from the example below, which counts with a flat ground of 50 cm². The plate has to be hotter than the outside of the glass, and by how much, nobody can say without measuring.
:::

## A hundred degrees in two millimetres {#sec:bat-through-the-glass}

How large are these steps? Begin with the heat itself.

::: example ex:bat-warm-the-water (How much heat, and how long?)
A flask has 250 mL of water at 20 °C. How much heat takes it to 80 °C, and how long does this last if 300 W get into the water?

The water has a mass of 250 g, and it gets 60 K warmer:
$$ q = \qty{250}{g} \times \qty{4.18}{J/(g K)} \times \qty{60}{K} = \qty{62700}{J} = \qty{62.7}{kJ}. $$
One watt is one joule in a second, so the time is
$$ t = \frac{\qty{62700}{J}}{\qty{300}{J/s}} = \qty{209}{s}, $$
which is three and a half minutes.

In a real flask it takes longer. The glass has to get warm too, and the room takes its share all the time. The sum gives the shortest time that is possible.
:::

Three and a half minutes sounds harmless. Now ask what the glass has to do for it. The heat goes through the ground of the flask, and laboratory glass is a poor conductor.

::: example ex:bat-through-the-glass (The step in the glass)
The flat ground of the flask has an area of 50 cm² and is 2.0 mm thick. All 300 W go through it. How much hotter is the glass outside than inside?

For a flat wall the heat in each second grows with the area $A$ and the difference $\Delta T$, and falls with the thickness $d$:
$$ P = \frac{\lambda A\,\Delta T}{d}. $$
The number $\lambda$ is the thermal conductivity of the material, and for laboratory glass it is 1.2 W/(m K) [@schott2026]. So
$$ \Delta T = \frac{P\,d}{\lambda A} = \frac{\qty{300}{W} \times \qty{0.0020}{m}}{\qty{1.2}{W/(m K)} \times \qty{0.0050}{m^2}} = \qty{100}{K}. $$
When the water is at 80 °C, the outer face of the ground is above 180 °C.

With a third of the power the step is a third, 33 K, and the warming takes three times as long. A hurry costs degrees.
:::

Look at the last line of the example again. The difference of temperature is the price for the speed. If you want the flask warm without a hot spot, you can take more time, or you can take more area. A flat plate touches the flask at the ground only. What if the heat could come from all sides?

## A bath {#sec:bat-a-bath}

::: definition def:bat-heating-bath (Heating bath) {lean="none: a definition, with nothing to prove"}
A **heating bath** is a warm liquid, or warm sand, that surrounds the part of the flask with the liquid in it. The plate heats the bath, and the bath heats the flask.
:::

This looks like a detour, and it is one. But think about what the wall of the flask can do now. It gets its heat from the bath, so no point of it can be hotter than the bath. If the bath is at 90 °C, there is no place in the flask at 180 °C, however long you wait. And the area is larger, because a round flask that sits in a bath takes in heat through nearly half of its surface or more.

The price is patience. A bath has to be warm itself before it can warm anything, and it stays warm when you want it cold. In the flask it is always a little colder than in the bath [@nichols2026baths]. How much, a second thermometer tells you, one in the liquid. In @fig:bat-bath-or-bare the same heat goes in from a plate and from a bath.

::: figure fig:bat-bath-or-bare {fig=f2-06-bath-or-bare width=1 interactive=bath-or-bare}
From the heater through 2.0 mm of glass into a stirred liquid of 60 °C, with 100 W. The plate touches 50 cm² of the glass and the bath 150 cm². How well the layer of liquid at the wall passes on heat was chosen for this drawing, 1000 W for each square metre and kelvin; it was not measured.
:::

Which bath? This depends on how warm the flask has to be.

| Bath | Goes up to about | What it is good at | How it fails |
| --- | --- | --- | --- |
| water | 100 °C | cheap, clear, does not burn | it evaporates, and the dish runs dry |
| silicone oil | 230 to 250 °C | clear, stays for weeks | water in it splatters when it is hot; too hot, it smokes and can burn |
| mineral oil | less than silicone oil in one source [@berkeley2013], more in another [@nichols2026baths] | cheap | it burns more easily |
| sand | 250 °C and far more | does not burn | slow; hot below and cool at the surface |
| metal block | read it on the block | dry, clean, nothing to spill | fits only the flasks for which it was made |

The limits for the liquids and the sand come from two teaching pages [@iowabath2026; @nichols2026baths], and they do not agree in every line. For mineral oil one of them goes up to 300 °C, only 10 degrees below the temperature at which the oil boils. A chemist does not take such a number from a table in a book, not even from this one. Each oil has a data sheet, and in its Section 9 stands a flash point. The bath has to stay well below it.

You see that the first question is always how warm, and the second one how the bath goes wrong. Water is the best bath as long as it is hot enough. @fig:bat-four-baths puts the two side by side.

::: figure fig:bat-four-baths {fig=f2-06-four-baths width=1}
Four baths, how far each of them goes, and what to look out for.
:::

## The sensor in the wrong place {#sec:bat-sensor}

Many hot plates have a probe on a cable. The probe goes into the bath, and the plate compares: is the bath below the wanted temperature? Then heat. Is it above? Then wait. This works well, as long as the probe is in the bath. Without the cable, the plate has only its own sensor, and @fig:bat-hot-plate-in-section shows where that one is.

::: figure fig:bat-hot-plate-in-section {fig=f2-06-hot-plate-in-section width=1}
What is under the top of a hot plate with a stirrer. The sensor sits at the plate, so the dial speaks of the plate and not of the bath. This is a drawing of the idea. The inside of a real plate looks different from maker to maker.
:::

What does the plate do if it is not? The third picture of @fig:bat-sensor-in-or-out is the case.

::: figure fig:bat-sensor-in-or-out {fig=f2-06-sensor-in-or-out width=1}
Three places for the probe. In (a) the plate holds the temperature of the bath, in (b) that of the liquid. In (c) the probe measures the air, and the plate heats and heats.
:::

At a medical school in New York somebody wanted an oil bath at 100 °C. The probe had been left on top of the dish and was not in the oil. So it measured the air, which was not at 100 °C and never would be. The plate did what it was told and heated on. Its surface could reach 550 °C. This oil catches fire by itself at 275 °C. After 10 to 15 minutes it burned [@weill2018].

The report tells of no injury. Somebody put an aluminium can over the dish, and without air the fire went out. The extinguisher had made it worse, because its jet spread the burning oil inside the hood.

Read the story once more and look for the mistake. No part was broken. The plate worked, and the probe worked. But the probe lay on top of the dish and not in the oil, and for ten minutes or more nobody noticed. The university wrote down what would have helped [@weill2018]. The plate should switch off by itself when its probe is not in the bath. The oil should have a flash point at least 50 °C above the working temperature. And whoever does this for the first time does it with somebody who knows the set-up.

There is a second report, from Berkeley in 2013. A borrowed plate of an older type had a dial that could turn past "off" to the highest step, and there it stood when the researcher thought that the plate was off. Half an hour later the oil burned. A person who poured a freezing cold liquid on the hot oil got burns on the hands and the face, because it boiled at once and threw the oil out of the dish [@berkeley2013]. Water does the same in hot oil. For an oil fire a laboratory has a lid, an extinguisher of the right kind, an alarm and a way out, and all four are found *before* the plate goes on.

## No flame, and still a fire {#sec:bat-no-flame}

"I have no flame here, only a hot plate. So nothing can catch fire." It sounds right, and it is wrong.

In @sec:lbl-where-it-starts a vapour needed two things to burn, enough of it in the air and a flame. A flame is only the usual way to make a small part of the mixture hot enough. A hot surface can do this too. Every vapour has a temperature at which it catches fire in air by itself, with no flame near it. It is called the *autoignition temperature*, and it is in Section 9 of the data sheet, next to the flash point.

| Liquid | Flash point | Catches fire by itself at |
| --- | --- | --- |
| diethyl ether | −45 °C | 160 to 180 °C |
| hexane | −22 °C | 225 °C |
| ethanol | 12 °C | 363 to 400 °C |
| ethyl acetate | −4 °C | 427 °C |
| acetone | −18 °C | 465 °C |

The values are from [@pubchem2026, compounds 3283, 8058, 702, 8857 and 180]. The two columns have nothing to do with each other: acetone has a much lower flash point than ethanol, and its vapour needs a hotter surface. And now the plate. Its surface can get to about 350 °C [@nichols2026plates], and the one in New York to 550 °C. For ether and hexane the plate is a flame that you cannot see. @fig:bat-flash-point-and-plate has the same numbers on one line.

::: figure fig:bat-flash-point-and-plate {fig=f2-06-flash-point-and-plate width=1}
Rings are flash points, filled marks are the temperatures at which the vapour catches fire by itself. A bar means that the sources give a range. The two marks in red lie below the 350 °C of a hot plate. The water bath is drawn at 60 °C.
:::

This is the second reason for a bath. Hot water at 60 °C cannot light any of the five.

## How it stops {#sec:bat-how-it-stops}

Suppose that the liquid suddenly boils much too hard. You switch the plate off. What happens then?

For some minutes, nothing much. The plate is hot, the oil is hot, and hot oil goes on heating the flask. It goes on being dangerous for a person as well. "Off" is not "cold". What helps at once is to take the bath away from the flask. So a chemist builds the apparatus with this moment in mind: the flask hangs in a clamp and carries itself, and the plate with the bath stands on a small lifting table. The table goes down, and the flask hangs in the air. It cools from this second on. @fig:bat-lift-to-stop shows both positions.

::: figure fig:bat-lift-to-stop {fig=f2-06-lift-to-stop width=1}
The stand carries the flask, and the table carries the plate and the bath. When the table goes down, the flask stays where it is.
:::

That is why the first thing in the set-up is not the heat but the clamp. It holds the flask at the neck. The clamp is fixed over the foot of the stand and not beside it, otherwise the stand can fall over (@fig:bat-clamp-over-the-foot).

::: figure fig:bat-clamp-over-the-foot {fig=f2-06-clamp-over-the-foot width=1}
The weight of the flask pulls straight down. In (a) the arrow meets the foot. In (b) it goes past the foot, and the stand tips.
:::

The clamp in @fig:bat-clamp-anatomy has two joints, and each has its own screw. The *boss* is the block that holds the arm on the rod. At the other end of the arm two jaws hold the neck of the flask. They have a soft layer, because steel on glass gives scratches, and a scratch is where glass breaks. A chemist checks both screws, since the flask falls if one of the two is loose. In many clamps the boss is a piece of its own, and a third screw holds the arm in it. Then all three are checked.

::: figure fig:bat-clamp-anatomy {fig=f2-06-clamp-anatomy width=1}
One kind of clamp, from above. The left screw holds the block on the rod, and the right one closes the jaws.
:::

The flask is filled to half at most, because a boiling liquid needs room. The level of the bath is about the level of the liquid. If the bath reaches higher, it heats a dry wall, and what dries there can burn like the soup (@fig:bat-bath-below-the-level).

::: figure fig:bat-bath-below-the-level {fig=f2-06-bath-below-the-level width=1}
In (b) the bath heats glass that has no liquid behind it. Drops dry on it, and the dry crust gets as hot as the bath.
:::

::: check chk:heat-comes-from-one-side
1. A plate shows 150 °C. A round flask stands on it, without a bath, and the liquid in it is at 60 °C. Where is the place with 150 °C, and where is the liquid hotter than 60 °C?
2. Which bath do you choose for a flask that has to be at 60 °C for two hours? What do you look at after an hour?
3. A probe hangs out of the bath and touches the table. Does the bath get too cold or too hot? Why?
4. A flask with hexane has to boil at 69 °C. Why does the chemist not put it straight on a plate that shows 250 °C?
:::

A bath makes sure that the wall is not too hot. It cannot help the middle of the flask, which only gets what the liquid itself carries there.
