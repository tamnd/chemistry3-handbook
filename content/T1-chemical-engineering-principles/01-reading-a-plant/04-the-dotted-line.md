---
title: The dotted line
---

A mill has nine boxes and some twenty arrows. You cannot hold all of them in your head. So you do what everybody does with a large thing: you look at one part of it and forget the rest for a while. For this you need to say exactly where your part ends.

::: definition def:pla-control-volume (Control volume) {lean="none: a definition, with nothing to prove"}
A **control volume** is the part of the world that you have chosen for an account. Its edge is a closed line on the drawing. We call it *the line* in this book, and we draw it dotted. It has no thickness, it holds nothing, and it need not follow any wall.
:::

::: figure fig:pla-dotted-line {fig=t1-01-dotted-line width=0.95}
A line round two boxes. Four arrows cross it, and they are the only ones that count. The arrow between the two boxes does not cross it.
:::

With the line on the paper there is only one thing to do. Walk along it once with your finger, all the way round, and write down each arrow that you meet. Some come in, and some go out (@fig:pla-dotted-line). This list is all that you need. The rest of the drawing you may forget.

## The same plant, many lines {#sec:pla-many-lines}

Where should the line go? There is no right place. There are useful places, and they depend on your question. Try it with @fig:pla-line-to-move.

::: figure fig:pla-line-to-move {fig=t1-01-line-to-move width=1 interactive=pla-line-to-move}
A plant of five boxes that takes the salt out of sea water. The line stands round the third and the fourth box. In the moving version you put it round other boxes, and the list below the drawing follows.
:::

Do you ask what the whole plant takes from the sea and gives back to it? Then draw the line round everything. The list is short. Sea water and a pinch of minerals go in. Fresh water, salty water and what the filter held back go out. Do you ask what the filter does? Then draw the line round the filter and nothing else. Do you ask how much goes through the pump? Then the line must *cut* the arrow at the pump. A line round the whole plant can never tell you.

::: figure fig:pla-line-through-a-stream {fig=t1-01-line-through-a-stream width=0.95}
The same two boxes with two lines. With the large line the stream between them does not count. With the small line it does.
:::

That is the rule to keep. *A stream is in your account only if it crosses your line* (@fig:pla-line-through-a-stream). If you want to know a stream, move the line until it cuts that arrow. If you want to get rid of a stream that you do not know, move the line until the arrow lies wholly inside.

Why does the stream inside not count? Think of two rooms with a door between them. When somebody goes from one room to the other, each room has a new number of people. The flat has the same number as before.

## A kettle and three lines {#sec:pla-kettle}

::: example ex:pla-kettle (Water, kettle, kitchen)
*The question.* A kettle has 800 g of water in it. It boils for a short time, and afterwards there are 780 g. The windows and the door of the kitchen are closed. How much mass went out? *(Our round numbers.)*

*The first line, round the water.* The line follows the surface of the water and the inside wall of the kettle. One stream of mass crosses it: steam, 20 g. Heat crosses it too, from below.

*The second line, round the kettle.* Now the metal, the lid and the cable are inside. The steam crosses this line at the spout, and it is again 20 g. But the heat no longer crosses the line. It is made inside. What crosses is electricity, through the cable.

*The third line, round the kitchen.* The steam is still in the room, in the air and as drops on the window. So the mass that crosses is
$$ \qty{0}{g} , $$
if no air creeps through the gaps. Only electricity comes in, and a little warmth goes out through the walls.

*Look back.* It was one kettle and one minute. The question "how much went out?" has the answers 20 g, 20 g and nothing. None of them is wrong. *Out of what?* is a part of the question.
:::

::: figure fig:pla-three-lines-round-a-kettle {fig=t1-01-three-lines-round-a-kettle width=1}
Three lines round one kettle: the water, the kettle, the kitchen. Red wavy arrows are energy, plain ones are mass.
:::

So when you read in the paper that "the plant gives off no water", ask first where the writer has drawn the line. Round the hall? Round the fence? Or round the plant and the power station that feeds it? People who argue about such a sentence often agree about the numbers and have two different lines in mind.

One more thing is easy to forget. The line stands at a place, and the account also has a *time*. The kettle was watched from the first moment to the last. If you choose another minute, you get another number. For a mill we say "in one hour" or "for 100 tonnes of cane".

::: figure fig:pla-check-what-crosses {fig=t1-01-check-what-crosses width=1}
For question 1 below. A small plant for yoghurt with four lines, A to D.
:::

::: check chk:pla-dotted-line
1. For each line in @fig:pla-check-what-crosses write the list: what goes in, what goes out.
2. You want to know stream 5, the plain yoghurt. Which of the four lines can help you, and which cannot?
3. A bath tub fills, and nothing runs out. You draw the line round the water. The water gets more. Does your line move? Which arrow crosses it?
4. Can a line have two arrows in and none out? Give an example from a house.
:::
