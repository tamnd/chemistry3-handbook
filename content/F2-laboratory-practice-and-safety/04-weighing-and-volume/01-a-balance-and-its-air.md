---
title: A balance and its air
---

Switch a kitchen scale on, wait for the zero, and blow gently on the empty pan from above. The display jumps up by a gram or more, if it is a sensitive one. Stop, and it falls back to 0.

Nothing was put on the pan. The scale has no way of knowing that. It feels a push from above, and it turns this push into grams as if a thing lay there at rest and the Earth pulled at it. Whatever else pushes or lifts the pan gets into the number too.

## The last digits {#sec:wei-last-digits}

How much this matters depends on the last digit. A kitchen scale shows steps of 1 g. A simple laboratory balance shows 0.01 g, and an analytical balance shows 0.0001 g, which is 0.1 mg. How little is that? Ordinary print paper has 80 g in a square metre. A piece of it that weighs 0.1 mg has an area of 1.25 mm², a crumb about as large as the full stop of a headline.

A balance that feels such a crumb also feels the breath of the person in front of it. So it lives in a glass box, as in @fig:wei-balance-with-doors, and the display counts only when the doors are shut.

::: figure fig:wei-balance-with-doors {fig=f2-04-balance-with-doors width=1}
A kitchen scale and an analytical balance. The glass keeps moving air away from the pan. The feet are turned until the bubble of the level is in the middle of its ring.
:::

A good place for it is a heavy table that does not shake, away from a window, a heater and a door. It has to stand level, because on a slope the pull of the Earth is not along the axis of the pan. It is switched on some time before the work, and the first readings of the day are not used: a balance needs to warm up [@nist2019gmp10].

## Four pushes that are not the sample {#sec:wei-four-pushes}

@fig:wei-what-moves-the-pan shows the four that you meet most often. Three of them make no noise and leave nothing to see.

::: figure fig:wei-what-moves-the-pan {fig=f2-04-what-moves-the-pan width=1}
Four pushes that are not the mass of the sample. The arrows show the way of the air, of the finger and of the pull.
:::

Moving air presses on the pan or lifts it. A door that opens, a fan or a sleeve is enough.

A warm thing makes its own wind. The air beside it gets warm and rises, and it drags at the walls. NIST is the national laboratory for measurements in the United States, and it reports what this does to polished weights. Weights of 20 g that were 4 °C away from the temperature of the balance were wrong by up to 0.2 mg, and at 1 kg a difference of 2 °C gave up to 3 mg [@nist2019gmp10].

A finger leaves grease and water on the glass, and a hand warms the air in the box. So people take clean glass for an analytical balance with tweezers, with tongs or with a strip of paper. The gloves of the laboratory help against the grease, and not against the warmth.

A charge pulls from a distance. Plastic that was rubbed in dry air sticks to a sleeve, and in the same way a charged plastic boat is pulled to the parts of the balance below it. The display creeps and does not come back to the same number. The cure is air that is not too dry: NIST asks for a relative humidity between 40 and 60 percent [@nist2019gmp10]. A magnet does the same to the steel inside, so a stirring bar on the pan is a poor idea.

Warm glass has one more trick, and it is easy to compute.

::: example ex:wei-warm-flask (A flask that is still warm)
A dry, open flask of 100 mL comes from a warm cupboard at 60 °C, as in @fig:wei-warm-flask. A second one, exactly like it, has stood beside the balance at 20 °C. The glass is the same. What is different?

The air inside. One mole of dry air weighs 28.97 g [@williams2024], and at normal pressure the gas law gives its mass in 100 mL. At 20 °C it is
$$ m = \frac{p\,V\,M}{R\,T} = \frac{\const{atm} \times \qty{0.1000}{L} \times \qty{28.97}{g/mol}}{\const[4]{R} \times \qty{293.15}{K}} = \qty{0.1204}{g}, $$
and at 60 °C
$$ m = \frac{\const{atm} \times \qty{0.1000}{L} \times \qty{28.97}{g/mol}}{\const[4]{R} \times \qty{333.15}{K}} = \qty{0.1060}{g}. $$
The balance does not feel the air inside a cold flask, since the air of the room carries it. In the warm flask a part of this air has left, and the flask floats a little. It reads low by 0.1204 − 0.1060 = 0.0144 g, about 14 mg. On a display with steps of 0.1 mg that is more than 140 steps. The stream of air along the outside comes on top.
:::

::: figure fig:wei-warm-flask {fig=f2-04-warm-flask-reads-light width=0.8}
One flask, weighed warm and weighed at the temperature of the room. The numbers on the displays are an example, and they show only the effect of the air inside.
:::

So the rule is dull and good: things wait beside the balance until they are as warm as the room. You need no thermometer to see when that is. While the flask cools, the display climbs. When it stands still, the waiting is over.

## Drift is not spread {#sec:wei-drift-and-spread}

Put one steel weight on two balances, and read each of them twenty times. You may see the two pictures of @fig:wei-drift-and-spread.

::: figure fig:wei-drift-and-spread {fig=f2-04-drift-and-spread width=1}
Twenty readings of one weight on two balances, in milligrams from the middle; simulated. (a) The readings jump up and down. (b) They walk.
:::

On the left the readings scatter. You cannot say what the next one will do, and the mean of many is better than one. F3, Chapter 3, is about this case.

On the right the balance walks. The room is getting warmer, or the balance was switched on a minute ago. This is called [drift]{.idx}, and it needs another cure. If you take more readings, you wait longer, and the balance walks farther.

How do you know which of the two you have? Take everything off the pan and look at the empty display, before the work and after it. If it does not come back to zero, the balance has walked. Then you weigh again, and you do not divide the difference by feeling. F3, Chapter 4, shows an order of weighings that takes a steady drift out.

## The button for zero {#sec:wei-tare}

Powder does not lie on a pan. It lies in a small tray, the [weighing boat]{.idx}, or in a beaker, and what these weigh is of no interest. For this the balance has a button.

::: definition def:wei-tare (Tare) {lean="none: a definition, with nothing to prove"}
The **tare** is the mass of the empty vessel. To tare a balance means to set its display to zero while the empty vessel stands on it. From then on the display shows
$$ m = m_\mathrm{all} - m_\mathrm{tare}, $$ {#eq:wei-tare}
where $m_\mathrm{all}$ is the mass of all that is on the pan and $m_\mathrm{tare}$ is the mass that was there when the button was pressed.
:::

Go through @fig:wei-tare-and-net from left to right. The boat weighs 1.37 g. After the button the display says 0.00, although the boat is still there. Powder goes in, and the display says 5.02 g, the powder without the boat. And then comes the picture that surprises people: all is taken off, and the empty scale shows −1.37 g.

::: figure fig:wei-tare-and-net {fig=f2-04-tare-and-net width=1}
One weighing in four pictures. The last display is right: there is now 1.37 g less on the pan than when the button was pressed.
:::

There is nothing wrong with it. The scale does not know what a boat is. It subtracts one number, and it goes on with it until you press again. So the negative number is useful. It tells you what the tare was, and if it is not the number that you wrote down at the start, something has moved.

Two habits follow. Write down the tare, and do not leave it to the memory of the balance, because somebody may press the button while you are away. And add the vessel in your head before you load the pan. A balance for 200 g carries the vessel too, whatever its display says.

::: check chk:a-balance-and-its-air
1. Which of the three displays in @fig:wei-three-displays do you write down?
2. A flask comes straight from the fridge onto the pan. Does it read too high or too low at first? Which way does the display go while you wait?
3. After ten weighings you clear the pan, and the display says 0.0008 g. What has happened, and what do you know about the ten?
4. A beaker weighs 48.20 g. You tare it and fill in water until the display says 25.00 g. What does the display say when the beaker is emptied, dried and put back? And what does it say when the pan is empty?
:::

::: figure fig:wei-three-displays {fig=f2-04-check-three-displays width=1}
For the first question. One closed jar is weighed three times. (a) A door is open. (b) The jar is at 60 °C. (c) The jar and the room are at 20 °C, and the doors are shut.
:::

Now the balance is at rest, and it tells the truth about what is on its pan. But the powder is wanted in the flask and not on the pan, and on the way there some of it gets lost.
