---
title: The tower that filled
---

A bank account does not care how rich you are. When more comes in than goes out, it grows. When less comes in, it shrinks. A tub of water does the same. That sounds easy, and still many people get it wrong. Soon you will see how many.

::: figure fig:tim-look-here-first {fig=t1-10-look-here-first width=1}
Look here first. One arrow in, one arrow out, and a line round the water. What the two arrows do not cancel is what moves the level.
:::

## How fast does it change? {#sec:tim-how-fast}

A tub has 20 L of water in it. In come 12 L in each minute, and 6 L leave in each minute. After one minute there are 6 L more. After two minutes there are 12 L more. So far you need no new idea.

But what if the flows change while you watch? Then you cannot say "in ten minutes". You can only say how fast it goes *now*. That is what the slope is for.

::: theorem thm:tim-content (A content that changes) {lean="none: it is the conservation of mass for a real box, written for a short time"}
Draw a closed line. Inside it is the mass $m$ of a substance that is not made and not used up. Then at each moment
$$ \frac{\mathrm{d}m}{\mathrm{d}t} = \dot m_\mathrm{in} - \dot m_\mathrm{out} . $$ {#eq:tim-content}
Here $\dot m_\mathrm{in}$ is the sum of all flows that go in, and $\dot m_\mathrm{out}$ is the sum of all flows that go out.
:::

Where does this come from? Take the account of @sec:mbl-store for a short time $\Delta t$. In come $\dot m_\mathrm{in}\,\Delta t$, and out go $\dot m_\mathrm{out}\,\Delta t$. The difference is stored. Divide it by $\Delta t$, and let the time get shorter and shorter. That is all.

Be careful with two signs that look alike. The $\dot m$ with its dot is a *flow*, something that crosses the line. The $\mathrm{d}m/\mathrm{d}t$ is a *change*, something that happens inside. They have the same unit, kilograms per hour, and still they are not the same thing. In a steady box the flows can be huge, and the change is zero.

For a liquid that keeps its density you may write volumes for masses: $\mathrm{d}V/\mathrm{d}t = \dot V_\mathrm{in} - \dot V_\mathrm{out}$. Keep in mind that this is a convenience. Kilograms are kept. Litres are kept only as long as nothing gets warmer. In a moment you will meet a tower where this mattered.

## Two flows, one level {#sec:tim-two-flows}

Now a drawing, and take a pencil for it. A pump takes 6 L/min out of a tank, all the time. The tap brings 12 L/min at first, but somebody turns it down slowly and evenly. After 20 minutes it is closed. At the start there are 20 L in the tank.

Before you look at @fig:tim-flow-above-level-below: draw the two flows, one above the other. Then draw below them how the content goes. When is there the most water in the tank?

::: figure fig:tim-flow-above-level-below {fig=t1-10-flow-above-level-below width=1}
Above the two flows, below the content. The four marked times are 5, 10, 15 and 20 minutes. The shaded part between the flows is the water that has been stored.
:::

Did you let the level fall from the first minute on, "because the tap brings less and less"? Then you are in good company. Look at minute 5. The tap has gone down to 9 L/min, but the pump takes only 6. So there are still 3 L more in each minute. The level *rises*, only more slowly than before. It rises until minute 10. There the two flows are equal, and at this moment the level stands still. This is its highest point: 50 L. Only then does it fall.

Three rules are enough for any such drawing:

- *Inflow above outflow:* the level rises, however the inflow itself may move.
- *The curves cross:* the level has a top or a bottom there. You know this from the water tower of @sec:mbl-store.
- *The area between the curves* is the water that is stored. In @fig:tim-flow-above-level-below the triangle has a height of 6 L/min and a length of 10 min, so $\frac{1}{2}\times 6 \times 10 = 30$ L. The content goes from 20 to 50 L.

Now to your bath from the beginning of the chapter. You turned the tap down to half. *You cannot say what the level does.* If the drain takes 8 L/min and the tap goes from 20 to 10 L/min, the bath still fills. If the drain takes 12 L/min, it empties. The change in the inflow says nothing. You have to compare the inflow with the *outflow*.

::: remark rem:tim-many-get-it-wrong (How many people get this wrong?)
At two famous universities 173 students were given a graph with the people who enter and leave a shop in each minute. Nearly all of them could say when the most people went in (96 percent). When were the most people *in* the shop? Only 44 percent found that. The students had all learned calculus. The authors say why: many people think that the content should look like the flow [@cronin2009]. This is no lack of mathematics. It is a drawing that you have not made yet. Now you have made it.
:::

::: figure fig:tim-draw-it-yourself {fig=t1-10-draw-it-yourself width=1}
Your turn. The flows are given and the axes below are empty. The tank has 30 L at the start. Begin with the places where the flows cross. The answer is in the solutions, with @chk:tim-tower.
:::

::: figure fig:tim-flows-by-hand {fig=t1-10-flows-by-hand width=1 interactive=tim-flows-by-hand}
You set the two flows of the first and the second half of an hour, and the content draws its own curve. Try to make the inflow fall while the level rises.
:::

## The morning in Texas City {#sec:tim-texas-city}

Now you can do the sum that nobody did on 23 March 2005. All the numbers of this story are from the report of the office that studied the accident [@csbtexascity2007].

The tower parts a mixture of light and less light oils, a bit like light petrol. It is a pipe that stands upright, 3.8 m wide and 52 m high. For some weeks it had been out of use, and on this morning it is started again. At 9:51 liquid begins to flow in. The way out is a valve at the foot. It is closed. The gauge at this valve still shows a flow of 4100 barrels a day. The operator knows that the valve is shut, and the office concludes that probably nothing flowed.

The people in the control room have a gauge for the level. But it can see only the lowest part of the tower, up to about 2.7 m. For all that is above it is blind. Through the whole morning it shows a number a little below its upper end, and the number even falls a little. So it looks as if all is well.

::: example ex:tim-tower (How full is the tower?)
*What we know.* The flow in is 20,000 barrels a day. A barrel of oil is 0.159 m³. The liquid stands 4.1 m high at 9:51. We take it that nothing goes out until 12:59.

*The flow in:*
$$ \dot V = \frac{\qty{20000}{} \times \qty{0.159}{m^3}}{\qty{24}{h}} = \qty{132.5}{m^3/h} . $$

*The tower* has the area $\frac{\pi}{4} \times (\qty{3.81}{m})^2 = \qty{11.4}{m^2}$. So the level rises by
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = \frac{\qty{132.5}{m^3/h}}{\qty{11.4}{m^2}} = \qty{11.6}{m/h} , $$
because out is zero.

*At 11:16,* after 1.42 hours, it stands at $4.1 + 11.6 \times 1.42 = 20.6$ m. The gauge for the level shows 2.6 m.

*At 12:59,* after 3.13 hours, 415 m³ have come in, and the sum gives $4.1 + 11.6 \times 3.13 = 40.4$ m.

*Is this true?* For 11:16 the report gives 67 feet, and that is 20.4 m. Our sum is off by the length of a hand. The office did the same sum with all the data of the plant. It found that at 13:13 the liquid would have stood at about 44 m, *if it had stayed cold*. We have less, because we stop 14 minutes earlier and take one round flow for the whole morning.

*And with the wrong gauge?* 4100 barrels a day are 27 m³/h. Then the sum is $132.5 - 27 = 105.5$ m³/h, and the level still rises by 9 m in each hour. Even with a wrong number the sum gives the alarm.
:::

::: figure fig:tim-tower-of-2005 {fig=t1-10-tower-of-2005 width=1}
The height of the liquid in the tower. The line is our sum, the points are from the report, and the flat row below is what the gauge showed.
:::

Look at the points in @fig:tim-tower-of-2005. At first they lie on our line. Later they lie above it. Is the sum wrong? No. The liquid was heated on this morning, and a warm liquid takes more room than a cold one. The *kilograms* are those of our sum. The *metres* are more. And here is the detail that you should remember. Shortly after one o'clock more flowed out than in, for the first time on this day. The mass in the tower fell, and *the level still rose*, because the liquid got warmer. The account counts kilograms, and a level is only one way to see them.

At 1:14 in the afternoon the liquid ran over the top into the pipes that lead away. A part of it came out into the open, a cloud of vapour formed over the ground, and at 1:20 it caught fire. Fifteen people died, and 180 were hurt.

::: figure fig:tim-tower-in-the-account {fig=t1-10-tower-in-the-account width=1}
The tower as a box. Two meters stand at its line, and the one at the way out is wrong. The sum beside it is one line of arithmetic, and it stood on no screen.
:::

What does the report say about the reasons? It has more than three hundred pages, and it names many: a gauge that was known to be faulty, a glass that nobody could see through any more, tired people, too few of them, a way to let off vapour that was out of date, and years of cuts in the money for the plant. One of the reasons belongs to this chapter. The flow in stood on one screen and the flow out on another one, and no screen had the difference (@fig:tim-tower-in-the-account). The office asked the refinery to change its screens, so that they "indicate material balance for distillation towers". The written steps for the start did not ask for this sum, and the training of the people did not teach it.

So this is the use of @eq:tim-content in a plant: *a content that nobody can see can still be known, if somebody counts at the line*.

::: figure fig:tim-check-level {fig=t1-10-check-level width=1}
Check question. Above are the flows of a tank for one hour. Which of the three contents below belongs to them?
:::

::: check chk:tim-tower
1. Which curve in @fig:tim-check-level is right? Say it with the crossing and not with a sum.
2. In a town more people move away each year than before. A newspaper writes: "So the town is getting smaller." What is missing?
3. The tower gets a second pump, so that 66 m³ leave it in each hour. How fast does the level rise now?
4. Draw the content for @fig:tim-draw-it-yourself.
:::
