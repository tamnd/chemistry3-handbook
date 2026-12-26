---
title: A line with two taps
---

A group visits a research laboratory. Behind a glass sash hang two long tubes, one above the other, with a row of taps. A pump hums. The guide says: "In one tube there is almost nothing. In the other one there is something that does nothing. The work needs both." What does she mean? @fig:air-double-line shows such a frame. All of this is work for trained people. A visitor looks, and this section explains what there is to see.

## Follow the gas {#sec:air-double-line}

::: figure fig:air-double-line {fig=f2-11-double-line width=1}
A double line, drawn as an idea. 1 bottle with nitrogen, 2 gas tube, 3 vacuum tube, 4 tap, 5 flask, 6 cold trap, 7 pump, 8 bubbler.
:::

The tool is called a double line. Start in @fig:air-double-line at the bottle (1). Nitrogen or argon flows from it into the lower tube (2). The upper tube (3) leads to a pump (7), which takes out what is in it. Between the two tubes and each flask (5) there is one tap (4). A line has several of them, so several flasks can hang on it at the same time.

Everything depends on the taps. @fig:air-valve shows one of them in its three positions.

::: figure fig:air-valve {fig=f2-11-valve-two-ways width=1 interactive=tap-with-two-ways}
One tap, three positions. The coloured way is open. No position joins the two tubes with each other.
:::

Look at the picture on the right first. The flask is joined to the gas. In the one on the left it is joined to the pump. In the middle the tap is closed, and what is in the flask stays there. So the person at the line never opens the flask to the room. The air goes out through one tube, and the nitrogen comes in through the other.

## One hundredth, three times {#sec:air-three-times}

A pump does not take out everything. Let us say that it leaves one hundredth. Then nitrogen fills the flask. Now the flask is full again, but only one hundredth of its gas is the old air, and it has mixed with the nitrogen. When the pump works a second time, it takes 99 parts in 100 of this mixture. What stays is one hundredth of one hundredth.

::: law law:air-fill-and-empty (Emptying and filling) {lean="none: a product of equal factors"}
A flask is emptied until the share $f$ of the gas is left, and then it is filled with a clean gas. After $n$ such steps the share of the first gas that is still in the flask is
$$ f^{\,n}. $$ {#eq:air-fill-and-empty}
:::

::: example ex:air-three-times (The answer to the Predict)
One percent is left each time, and it is done three times:
$$ \qty{0.01}{} \times \qty{0.01}{} \times \qty{0.01}{} = \qty{0.000001}{} . $$
That is one part in a million. The litre of air in @ex:air-litre brought 8.4 mmol of oxygen. After three steps 8.4 nmol are left, and that is 8.4 millionths of a millimole. For the batch of 1 mmol it does not matter any more.
:::

Did you say one three-hundredth in the Predict? Then you added where you had to multiply. Each step takes its share from what the step before has left. The rinses of a vessel in F2, Chapter 5, follow the same rule. @fig:air-fill-and-empty shows the way down for three pumps.

::: figure fig:air-fill-and-empty {fig=f2-11-fill-and-empty width=0.8 interactive=empty-and-fill}
What is left of the first oxygen. From one line of the grid to the next it is a hundred times less.
:::

Compare the lines. A poor pump that leaves 20 percent needs nine steps for one part in a million. A better one that leaves 1 percent needs three. More steps can stand in for a better pump.

The law tells the best case. It counts only the air that was in the space of the flask. It knows nothing of the film of water on the glass, of the air dissolved in a liquid, or of a joint that leaks. You met these three in @fig:air-comes-in, and no number of steps stops a leak.

## A door that opens one way {#sec:air-bubbler}

Now the flask is closed and full of nitrogen. It looks perfect. In truth it is dangerous. Suppose that the flask gets warm, or that the reaction gives off a gas. The pressure rises, and the gas has nowhere to go. Then the weakest piece gives way, and nobody knows which one that is.

So an apparatus that keeps air out must still let gas out. How can a hole let gas out and no air in? @fig:air-bubbler has the answer.

::: figure fig:air-bubbler {fig=f2-11-bubbler width=0.8}
A bubbler. (a) Gas from the line pushes through the oil and leaves as bubbles. (b) If no gas flows, the oil closes the way.
:::

A small tube ends under the surface of some oil. The gas has to push down only one centimetre of oil. For this it needs less than 100 Pa above the pressure of the room, a thousandth of the pressure of the air. The way back is closed, because the oil lies between the room and the line. A safety office of a university asks for a bubbler on each line of this kind, so that the pressure cannot rise [@pennvacuum2026].

The bubbles tell the group something too. As long as they come, gas flows out and not in.

## A trap that is colder than the air {#sec:air-cold-trap}

Look at number 6 in @fig:air-double-line, between the line and the pump. Vapours of a solvent must not get into the pump. They would spoil its oil or come out at its end into the room.

::: definition def:air-cold-trap (Cold trap) {lean="none: a definition, with nothing to prove"}
A **cold trap** is a cold vessel in the way of a gas. Vapours that freeze or become liquid at its temperature stay in it, and the rest goes on.
:::

Many traps stand in liquid nitrogen, which boils at −196 °C. At this temperature the vapour of every usual solvent freezes on the wall. But something else becomes liquid there too. Look at the scale in @fig:air-trap.

::: figure fig:air-trap {fig=f2-11-cold-trap width=1}
(a) A cold trap in section. The vapour meets the cold wall and stays. (b) Oxygen becomes liquid at −183 °C, and liquid nitrogen is 13 degrees colder than that [@nistfluids2026].
:::

If air leaks into the line, its oxygen becomes liquid in the trap. Nobody planned it, and it is one of the worst things that can happen here. Liquid oxygen with a little solvent in it can react in one blow. And even without any solvent it is a danger, because it becomes a gas again when the trap gets warm. One teaspoon of it, 5 mL, makes more than 4 L of gas. In 2021 a glass trap in a university laboratory burst in this way, at the end of the work, when the cold was taken away from it [@northwesterntrap2021]. What could have warned the group? @fig:air-blue shows it.

::: figure fig:air-blue {fig=f2-11-blue-in-the-trap width=0.8}
A sign that everybody at a line has to know. A pale blue liquid in a trap can be oxygen. Frost on the glass can hide it.
:::

Oxygen is pale blue as a liquid. So this is the sign: something blue in a cold trap. Nobody touches it and nobody looks closer. The people warn each other, leave the room, and call the person in charge. But the safety office that looked into the accident adds a warning: frost on the glass or a frozen solvent can hide the colour [@northwesterntrap2021]. "I see nothing blue" does not prove that it is safe. A sound is a sign too: in 2024 somebody who walked past heard that a trap was not tight [@ucitrap2024].

What stands higher on the ladder than a good eye? Another trap. The same office advises to cool with dry ice wherever that is cold enough. At −78 °C oxygen cannot become liquid.

## Glass that carries the air {#sec:air-thick-glass}

When a flask is empty, the air presses on it from outside. It does so with 10 N on each square centimetre, as if a bottle of one litre stood on it. A round bottom 10 cm across has an area of 79 cm² in its cross-section. That makes almost 800 N, the weight of a grown person. Which of the three flasks in @fig:air-thick-glass can carry this?

::: figure fig:air-thick-glass {fig=f2-11-thick-glass width=1}
(a) A round wall passes the push on along the glass. (b) A thin flat bottom bends, and glass that bends can break. (c) A star crack is the place where it starts.
:::

Only the first one. The thin flask with a flat bottom cannot, and neither can the round one with the crack like a star. If it breaks, the pieces first fly inwards and then across the room. For this reason only glass that was made for a vacuum is used, somebody looks at it against the light each time, and a net, a tape or a plastic coat holds the pieces together. A shield or the sash of the hood stands before the face the whole time [@pennvacuum2026].

## A box with two gloves {#sec:air-glove-box}

Some work cannot be done through a tap: to weigh a powder, or to put a crystal under a lens. Then the whole work goes into the gas, and only the hands follow, as in @fig:air-glove-box.

::: figure fig:air-glove-box {fig=f2-11-glove-box width=1}
A glove box. 1 window, 2 gloves, 3 lock with two doors, 4 the gas goes round through a filter, 5 meters for oxygen, water and pressure.
:::

The box is full of nitrogen or argon. The gas goes round through a filter that takes out the last traces of oxygen and water. The gloves are thick, and they are fixed to the window. So the hands are in the box, but they are not in its gas.

How does a flask get in without the air? Through a small room with two doors, the lock. @fig:air-lock shows it four times.

::: figure fig:air-lock {fig=f2-11-through-the-lock width=1}
The way through the lock. One of the two doors is always closed, and between them the air is taken out and nitrogen comes in, several times.
:::

You know what happens between the doors. It is the emptying and filling of @sec:air-three-times once more, now with a small room in the place of the flask. The flask in the picture is open, and this has a reason. A flask that was closed tight would bring its own air along. And with the air inside and nothing outside, its glass could burst.

The weak place is easy to guess. A guide of a university calls the gloves the weakest part of the box, and small holes in them the most common way for air to get in [@mitglovebox2023]. A ring or a sharp edge is enough. The hole works in both directions, so what is in the box can also come out to the hand.

## Three ways to be hurt {#sec:air-three-ways}

All these tools protect a substance from the air. Do they protect the people too? Only in part, and each of them brings a danger of its own. @fig:air-three-ways puts these dangers side by side.

::: figure fig:air-three-ways {fig=f2-11-three-ways-to-injure width=1}
Three ways in which the tools against air can injure, and what stands against each one.
:::

The first way is fire, when air gets to the substance after all. The next section is about such a day. The second way is pressure. It can be too low, as in the empty flask, or too high, as in a trap that gets warm. And it is highest in the gas bottle of @fig:air-gas-bottle.

::: figure fig:air-gas-bottle {fig=f2-11-gas-bottle width=0.6}
A gas bottle. (a) In use, with a chain and a regulator. (b) On its way, with a cap over the valve and on a cart.
:::

A full bottle can have more than 130 times the pressure of the air [@ucrgas2026]. If it falls and the valve breaks off, the gas streams out on one side and drives the bottle like a rocket. So it stands on a chain. When it moves, the regulator is off, a cap protects the valve, and it rides on a cart.

The third way makes no noise. Nitrogen is not a poison, and four fifths of each breath are nitrogen. But it can take the place of the oxygen.

::: example ex:air-nitrogen-in-a-room (Ten litres on the floor)
A vessel with 10 L of liquid nitrogen breaks in a closed room of 20 m³. How much oxygen is left in the air?

One litre of liquid nitrogen has a mass of 806 g [@nistfluids2026], and with 28.0 g/mol it holds 28.8 mol. At 20 °C a mole of gas takes 24.1 L. So one litre of the liquid becomes
$$ \qty{28.8}{} \times \qty{24.1}{L} \approx \qty{690}{L} $$
of gas, and ten litres become 6.9 m³.

This gas needs room. Let us be careful and say that it pushes out fresh air first and then mixes with the rest. Then 13.1 m³ of air stay, and the share of the oxygen is
$$ \frac{\qty{13.1}{m^3}}{\qty{20}{m^3}} \times \qty{0.209}{} = \qty{0.137}{} , $$
or 13.7 percent. If the nitrogen mixes at once, some of it leaves with the air, and the answer is 14.8 percent. Both numbers are a mean over the whole room. The cold gas is heavier than the air and stays near the floor at first, so close to the vessel there can be far less oxygen than that.
:::

What do such numbers mean for a person? An American safety board has a table. Already at 16 percent a person thinks and moves less well. At 14 percent a person tires quickly, moves badly and judges badly. Below 10 percent people cannot move, and they faint and die [@csbnitrogen2003]. The worst part is that nobody notices it. Nitrogen has no smell, and the body gives no warning when oxygen is missing. @fig:air-room shows how much the size of the room decides.

::: figure fig:air-room {fig=f2-11-nitrogen-in-a-room width=1 interactive=nitrogen-in-a-room}
The oxygen in four closed rooms after liquid nitrogen has become a gas, counted in the careful way of @ex:air-nitrogen-in-a-room.
:::

The smallest room is the size of a lift. There a few litres do what needs a whole vessel in a laboratory. So a trained group never rides with the vessel [@unmcnitrogen2026]. @fig:air-lift shows what it does.

::: figure fig:air-lift {fig=f2-11-dewar-and-lift width=0.8}
Liquid nitrogen in a lift. One person sends it, another one waits upstairs, and nobody rides with it.
:::

A lift can stop between two floors, and then nobody can open the door. For the same reason a person at each end takes care that no stranger gets in.

These are not rare accidents. The safety board counted 85 accidents with nitrogen at work in the United States from 1992 to 2002. In them 80 people died, and about one in ten of the dead had gone in to help somebody [@csbnitrogen2003]. So where a person lies on the floor of such a room, the others do not run in. They call for help, and a crew with its own air goes in.

::: misconception mis:air-only-nitrogen (It is only nitrogen, and that is not a poison)
The second half is true. Nitrogen does nothing to the body, and we breathe it all day. But a danger does not need a poison. In @sec:air-three-ways nothing was added that harms. Something was taken away. What a laboratory needs against it is moving air, a meter that sounds an alarm when the oxygen falls, and few litres in one room.
:::

::: check chk:air-line
1. In @fig:air-double-line one of the flasks is joined to neither tube. Which one, and what is in it if it was filled with nitrogen before?
2. A pump leaves 5 percent each time. How many steps are needed until less than one part in a thousand is left?
3. Why must a flask with nitrogen not be closed on all sides while something in it gives off gas?
4. The trap is covered with frost, and nobody sees a blue colour. Is that enough to say that there is no oxygen in it?
5. A room has 40 m³, and 5 L of liquid nitrogen become a gas in it. Which share of oxygen do you find in the careful way?
:::

You can now read the frame behind the glass. One tube takes away, the other one gives, and the bubbler, the net, the chain and the empty lift are there for the people. All of this was known in 2008. The last section is about a day on which it was not enough to know it.
