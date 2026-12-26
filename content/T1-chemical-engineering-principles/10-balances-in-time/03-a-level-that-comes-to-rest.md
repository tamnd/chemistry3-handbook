---
title: A level that comes to rest
---

A bucket has a hole near its foot. You put it under a tap. The water rises, and more and more runs out of the hole. What happens in the end? Does the bucket run over, does it empty, or is there a third possibility?

## The hole knows the level {#sec:tim-hole}

So far nobody asked where the outflow came from. A pump took it, always the same. Now the outflow depends on the *content itself*. The higher the water stands above the hole, the harder it presses, and the faster it runs out.

::: figure fig:tim-leak-grows-with-level {fig=t1-10-leak-grows-with-level width=1}
The same bucket at three levels. Four times the height gives a jet that is twice as fast, not four times as fast.
:::

How much faster? In Volume P4 there is an emptying bottle (@sec:fad-bottle). The speed of the water in the hole goes with the *root* of the height: $v = \sqrt{2gh}$. This is the speed that a stone has after falling through the same height. For a bucket with four small holes we take these round numbers of ours:

| Level above the holes, cm | 0 | 1.25 | 5 | 11.25 | 20 |
| ------------------------- | ---: | ---: | ---: | ---: | ---: |
| Out of the holes, mL/s | 0 | 1.25 | 2.50 | 3.75 | 5.00 |

Four times the level, twice the flow. In a formula: $\dot V_\mathrm{out} = k\sqrt{h}$, and here $k = 2.50/\sqrt{5} = 1.118$, with the flow in mL/s and the level in cm.

## Look for the crossing {#sec:tim-crossing}

Now the tap brings 3.75 mL/s, always the same. Where does the level end? You could write down @eq:tim-content with a root in it and solve that. But the question was only *where*, not *when*. For this you need no calculus at all. At rest nothing is stored, so out is in:
$$ k\sqrt{h_\infty} = \dot V_\mathrm{in} . $$ {#eq:tim-rest-level}

Draw both flows against the level and not against the time. The inflow does not care about the level, so it is a flat line. The outflow is a curve that rises. Where they cross, the level comes to rest (@fig:tim-crossing-of-in-and-out).

::: figure fig:tim-crossing-of-in-and-out {fig=t1-10-crossing-of-in-and-out width=1}
In and out against the level. Left of the crossing more comes in, so the level moves to the right. Right of the crossing more goes out, so it moves to the left. All ways lead to 11.25 cm.
:::

The drawing says more than the formula. Look at the arrows. If the level is too low, less runs out than comes in, and the water rises. If it is too high, more runs out, and the water falls. From both sides it is driven to the crossing. Nobody has to adjust anything. A steady state that comes back by itself like this is called *stable*.

::: figure fig:tim-from-both-sides {fig=t1-10-from-both-sides width=1}
Two narrow buckets under two equal taps. One starts empty, and the other one is filled up to 20 cm. After an hour you can hardly tell which was which.
:::

And now the question at the beginning has its answer. There is a third possibility, and it is the usual one: the level comes to rest, *while the water runs on*. If you look only at the level, you think that nothing happens. In truth 3.75 mL come and go in each second. This is what "steady is not at rest" means, and you can hold it in your hands in @lab:tim-leaking-bottle.

::: example ex:tim-leak (Twice the tap)
*The tap brings 2.5 mL/s and then twice as much. Where does the level stand each time?*

From the table: at 2.5 mL/s it rests at 5 cm. For 5.0 mL/s the root has to be twice as large, so the level is *four* times as high: 20 cm.

*And a tap with 6 mL/s?* Then $h_\infty = (6/1.118)^2 = 28.8$ cm. A bucket that is only 25 cm high has no crossing at all. It runs over.

*Check with the units:* $k$ has the unit mL/s for a root of a centimetre. So $\dot V_\mathrm{in}/k$ is a root of a centimetre, and its square is in centimetres.
:::

The last case is important. *A crossing is not guaranteed.* The dangerous question in a plant is often not "how fast does it rise?" but "is there a crossing at all, and does it lie inside the wall?" The tower in @sec:tim-texas-city had none. Its outflow was zero at every level.

::: remark rem:tim-unstable (When the arrows point the other way)
Turn the drawing round in your head. Imagine an outflow that gets *smaller* when the content grows, for example a door that is blocked more and more when many people push. There is still a crossing. But now a content that is a little too large grows further, and one that is a little too small shrinks further. Nobody ever finds such a box at its crossing for long. In Volume T8 the content is heat, and then this has a name of its own.
:::

## A fixed share leaves {#sec:tim-fixed-share}

There is one kind of outflow that you will meet again and again: the outflow is a fixed *share* of the content. The stirred tank was like this. In each minute a twentieth of the salt left. Many other things behave alike, at least roughly: the carbon dioxide in a room with an open window, a medicine in the blood, the heat in a house.

Say that such a box starts empty, and a steady flow comes in. How does it fill?

::: theorem thm:tim-to-rest (A content that comes to rest)
A box starts empty. A steady flow $\dot m_\mathrm{in}$ goes in, and in each unit of time the share $1/\tau$ of the content leaves. Then
$$ m = \dot m_\mathrm{in}\,\tau\,\left(1 - \mathrm{e}^{-t/\tau}\right) . $$ {#eq:tim-to-rest}
The content goes to $m_\infty = \dot m_\mathrm{in}\,\tau$. After three mean times it is within 5 percent of it.
:::

::: lean thm:tim-to-rest
**A computer checked this.** Lean checked that the account and the curve of @eq:tim-to-rest say the same. The content comes as near to $\dot m_\mathrm{in}\,\tau$ as you like, and from three mean times on more than 95 percent of it are there. That the flow is steady, and that the share $1/\tau$ does not change, went in as it is.
:::

*Why?* The account is $\mathrm{d}m/\mathrm{d}t = \dot m_\mathrm{in} - m/\tau$. At rest it is zero, so $m_\infty = \dot m_\mathrm{in}\,\tau$. Now do not ask for the content but for the *distance* to the end, $m_\infty - m$. This distance washes out like the salt in our tank, with the same $\tau$. Volume F1 has the steps (@der:req-distance). At the start the distance is all of $m_\infty$, and after three mean times 5 percent of it are left.

So you need two questions and no calculus. *Where does it end?* Flow times mean time. *When is it there?* After about three mean times. Everything else is the same curve each time (@fig:tim-start-of-a-leaking-tank).

::: figure fig:tim-start-of-a-leaking-tank {fig=t1-10-start-of-a-leaking-tank width=1}
A box that fills while a fixed share leaves it. It is the curve of the tank that washes out, turned upside down.
:::

::: example ex:tim-room (Three people in a small room)
Three people sit in a room with 50 m³ of air. Each one breathes out 0.018 m³ of carbon dioxide in an hour. This is a usual value for adults who sit and talk a little [@persily2017]. Through gaps and a small vent come 30 m³ of fresh air in each hour, and as much leaves. *Where does the carbon dioxide end, and when?*

*The mean time:* $\tau = 50/30 = 1.67$ h.

*The end:* in come $3 \times 0.018 = 0.054$ m³/h. At rest as much must leave with the 30 m³/h of air. So the air has
$$ \frac{\qty{0.054}{m^3/h}}{\qty{30}{m^3/h}} = \qty{0.0018}{} $$
more carbon dioxide than the air outside. That is 1800 ppm. With about 420 ppm outside the room comes to 2220 ppm.

*When?* After three mean times, so after 5 hours, it is within 90 ppm of this. After the first hour it is at $420 + 1800 \times (1 - \mathrm{e}^{-0.6}) = 1230$ ppm.

*What if the room were twice as large?* Then the end is the *same*: 1800 ppm more than outside. Only the way there takes twice as long. The volume says when. The flow of fresh air says where.
:::

Read the last lines once more. "The room is large, so it needs no window." For a meeting of one hour this is nearly right. For a night it is wrong.

## The same question for a lake and for the air {#sec:tim-lakes}

*Content divided by flow* is a question that you can ask of anything that has a line round it. The answers go from minutes to centuries (@fig:tim-lakes-and-rooms).

::: figure fig:tim-lakes-and-rooms {fig=t1-10-lakes-and-rooms width=1}
Content, flow and mean time for five boxes. The scale at the bottom has a factor of ten between two lines.
:::

- *Your own body.* Adults between 18 and 40 years exchange about a tenth of their water in one day. This is a mean of measurements with heavy water on many people [@yamada2022]. So a molecule of water stays with you for about ten days.
- *The air of the Earth* loses 505,000 km³ of water as rain and snow in a year, and a drop stays in it for 9 days on average [@wikipediawatercycle2026]. Turn the question round, and you get the content: $505{,}000 \times 9/365 = 12{,}500$ km³. What evaporates today falls as rain next week.
- *Lake Erie* has a volume of 484 km³ and a mean time of 2.6 years. *Lake Superior* has 12,100 km³ and needs 191 years [@epagreatlakes2026].

What does this mean for a lake that has been polluted, once the pollution has stopped? If the lake were stirred well, and if the dirt left only with the river, then a tenth of it would remain after 2.3 mean times. For Lake Erie this is 6 years. For Lake Superior it is 440 years. The second sentence is a reason to be careful *before* something runs in. It is also a model with two big "ifs". Real dirt sinks to the ground, is eaten or evaporates.

::: figure fig:tim-check-where-it-stops {fig=t1-10-check-where-it-stops width=1}
Check question. The inflow and the outflow of a tank against its level, in three drawings. Where does the level end if it starts at 40 cm?
:::

::: check chk:tim-rest
1. Answer the question of @fig:tim-check-where-it-stops for each of the three drawings.
2. The leaking bucket rests at 5 cm. Now two of its four holes are closed, and the tap stays the same. Where does it rest?
3. A room is at rest at 1400 ppm, and outside there are 420 ppm. The flow of fresh air is doubled. Where does the room go?
4. A person drinks more water each day than before. What happens to the content of the body, and what happens to the mean time?
:::
