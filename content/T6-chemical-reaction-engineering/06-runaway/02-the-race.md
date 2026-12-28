---
title: The race at the wall
---

The last section let a mixture make 10 W in each litre, as warm or as cold as it was. No reaction is so patient. Warm it, and it runs faster, and it makes its heat faster, too. Now two things change with the temperature: what is made and what is taken. Which of them grows faster?

## A curve and a line {#sec:rwy-curve-and-line}

We need a model mixture. It makes 1 W in each litre at 300 K, and its barrier is 80 kJ/mol. *It is no substance, and all its numbers are invented.* It sits in our cube of 10 cm in still air. The wall has the temperature of the air, 300 K.

*The heat made.* It follows the law of Arrhenius, so it climbs like a rate constant (@law:fas-arrhenius). At 300 K it is 1 W for each litre, at 310 K it is 2.8 W, at 320 K it is 7.4 W, and at 330 K it is 18 W.

*The heat removed.* The wall takes more when the mixture is warmer, in proportion to the difference. For the cube of 10 cm it is 0.6 W for each litre and each degree. At 310 K the wall takes 6 W, at 320 K 12 W, at 330 K 18 W. This is a straight line, and it starts at the temperature of the *wall*.

In Chapter 5 a tank had such a line, too, and there the stream carried the heat. The heat made was an S there, because the feed ran short at high temperatures. In a closed pot at its first minutes nearly all of the reactant is still there. We leave the feed out of the sum, and so the curve does not bend over. This is the great simplification of this chapter, and @sec:rwy-what-the-model-hides comes back to it.

::: figure fig:rwy-line-and-exponential {fig=t6-06-line-and-exponential width=1}
The cube of 10 cm. The red curve is what the mixture makes, and the blue line is what the wall takes. They meet twice, and only one of the two meetings lasts.
:::

Read @fig:rwy-line-and-exponential from the left. The mixture starts at 300 K, as warm as the wall. There the wall takes nothing, and 1 W is made. So it gets warmer. At 302 K both are equal, and the vessel stands still, two degrees above the air. Push it a little: at 305 K the wall takes 3 W and only 1.7 W are made, so it comes back. This state lasts.

The second meeting is at 330 K. There the curve is steeper than the line, and the slope test of Chapter 5 gives its verdict: this state does not last (@prop:hys-slope-test). At 329 K the vessel cools down, all the way to 302 K. At 331 K it goes the other way.

And what waits for it up there? In Chapter 5 a third crossing came, a hot state at which the feed ran short. Here nothing comes.

::: definition def:rwy-thermal-runaway (Thermal runaway) {lean="none: a definition"}
**Thermal runaway** is the warming of a reacting mixture that speeds itself up, because the mixture makes heat faster than its surroundings can take it, and because this gap grows with the temperature.
:::

::: aside {title="Where the words come from" kind=etymology}
A horse that has thrown off its rider and gallops away is a *runaway*. So was a cart on a hill without a brake. Both have one thing in common with the vessel: whoever stands beside them and pulls at the reins comes too late.
:::

## A line that gets flatter {#sec:rwy-line-gets-flatter}

Now take the same mixture and larger cubes. The red curve does not change. It belongs to a litre of the mixture. The line changes, because the wall for each litre shrinks (@prop:rwy-surface-and-volume). In a cube of 20 cm the wall takes 0.3 W for each litre and degree, and in one of 30 cm only 0.2 W.

::: example ex:rwy-three-cubes (Ten, twenty, thirty)
*The question.* How warm does the mixture get in a cube of 10, 20 and 30 cm?

*What to do.* Look for the first temperature above 300 K at which the wall takes as much as is made. A table does it.

<!-- chb:allow H003 one table: heat made and heat removed of the model -->
| at | made | 10 cm takes | 20 cm takes | 30 cm takes |
| :-- | --: | --: | --: | --: |
| 300 K | 1.0 W | 0 | 0 | 0 |
| 305 K | 1.7 W | 3.0 W | 1.5 W | 1.0 W |
| 310 K | 2.8 W | 6.0 W | 3.0 W | 2.0 W |
| 315 K | 4.6 W | 9.0 W | 4.5 W | 3.0 W |
| 320 K | 7.4 W | 12.0 W | 6.0 W | 4.0 W |

*The cube of 10 cm* stands at 302 K.

*The cube of 20 cm.* At 305 K the wall still takes less than is made, and at 310 K a little more. In between lies the meeting, at 307 K.

*The cube of 30 cm.* There is no line of the table in which the wall takes enough. It gets warmer, and warmer, and it does not stop.

*Look back.* Imagine that you had built the first two. From 10 to 20 cm the temperature rose by five degrees. Would you have guessed what the third one does?
:::

Between 20 and 30 cm there is a last cube that can still stand. Its line only just touches the curve (@fig:rwy-touch).

::: figure fig:rwy-touch {fig=t6-06-touch width=1}
The last line. It meets the curve at one point, and there the two have the same slope. For our mixture this is the cube of 21 cm.
:::

Look where this point lies: 10 degrees above the wall. Not 100, and not 50. A vessel of this model is lost when it is only about ten degrees warmer than its surroundings. A hand on the wall would say "a little warm".

::: figure fig:rwy-no-crossing {fig=t6-06-no-crossing width=1}
The cube of 30 cm. The red curve is above the line at each temperature. The height of the pale area is the heat that stays in the litre.
:::

Behind the edge there is no crossing at all. The heat that stays behind warms the mixture, and the gap between the two lines says how fast (@fig:rwy-no-crossing). At first the gap gets *narrower*. The warming slows down, and everything looks as if it came to rest. Then the gap opens again, and from now on it only grows.

## A warmer wall {#sec:rwy-warmer-wall}

There is a second road to the edge, and nobody has to build anything for it. Leave the cube at 10 cm and let the *room* get warmer. The line keeps its slope and moves to the right, because it starts at the temperature of the wall.

::: figure fig:rwy-warmer-wall {fig=t6-06-warmer-wall width=1 interactive=rwy-warmer-wall}
The cube of 10 cm with a wall at three temperatures. The mixture and the vessel are the same. On screen you move the temperature of the wall and count the crossings.
:::

::: example ex:rwy-warmer-wall (A warm day)
*The question.* The wall gets warmer in steps, from 300 to 308 K. Where does the mixture stand?

<!-- chb:allow H003 one table: the state of the model for a wall that gets warmer -->
| wall | 300 K | 302 K | 304 K | 306 K | 307 K | 308 K |
| :-- | --: | --: | --: | --: | --: | --: |
| mixture | 302.1 K | 304.7 K | 307.7 K | 311.4 K | 313.9 K | no answer |
| above the wall | 2.1 K | 2.7 K | 3.7 K | 5.4 K | 6.9 K | |

*Look back.* The wall got warmer by seven degrees, and the mixture by twelve. That is not yet frightening. The eighth degree has no answer at all.
:::

So one mixture in one vessel can be safe in winter and lost in summer. The same happens when a cooling pump stops. Then the wall is no longer as cold as it was, and it takes less for each degree, too: the line moves *and* gets flatter.

## No slow end {#sec:rwy-no-slow-end}

::: figure fig:rwy-two-histories {fig=t6-06-two-histories width=1}
Two vessels of the model, one 3 percent below the edge and one 3 percent above it. The graph has no units, because it is the same for each mixture that follows the model.
:::

What does somebody see who stands beside it with a thermometer? @fig:rwy-two-histories has two vessels that are nearly the same. For a long time their curves lie on each other. Both climb, and both slow down. At this moment the person writes "it is settling" for both. The first one does settle. The second one creeps through the narrow place of @fig:rwy-no-crossing, and then it leaves.

If no heat gets out at all, a single curve tells the story (@fig:rwy-no-warning). We count the time from the start to the end as 1. The rise is counted in steps. One step makes the reaction 2.7 times faster, and for our mixture it is 9.4 degrees. After half of the time the mixture is 0.7 steps warmer, about 6 degrees. After three quarters of the time it is 1.4 steps, 13 degrees. All the rest comes in the last quarter.

::: figure fig:rwy-no-warning {fig=t6-06-no-warning width=1}
A vessel that loses no heat. The rise against the time, both without units. The three squares are at one half, three quarters and nine tenths of the time.
:::

*This is why nobody waits for a runaway to show itself.* The thermometer tells the truth, but it tells it late. The person who sees the steep part does not have half of the time left. There are minutes, or less. What helps must be there before: a mixture that cannot do it, a cooling that does not fail, a way out that opens by itself. Whoever stands near a real vessel that warms without a reason gives the alarm and leaves. This is no moment to try something.

::: check chk:rwy-where-are-we
::: figure fig:rwy-check-where-are-we {fig=t6-06-check-where-are-we width=1}
The same mixture in three vessels P, Q and R.
:::

1. Which vessel in @fig:rwy-check-where-are-we can stand still for ever, which one is at its last point, and which one is lost?
2. Which of the three is the largest, if all of them stand in the same air?
3. A vessel stands two degrees above its wall and has done so for a week. Somebody warms the mixture from outside by five degrees, once, and takes the heater away. Does it run away? It is the cube of 10 cm.
:::

You can now say why there is a warning zone and no slow end. But the graph needs a table for each mixture. Is there one number that says how far away the edge is?
