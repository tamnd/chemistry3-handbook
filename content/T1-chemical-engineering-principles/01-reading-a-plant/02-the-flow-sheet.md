---
title: The flow sheet
---

One box is a word. A plant is a whole sentence, and it needs a grammar. The grammar has three parts: boxes, arrows and numbers.

::: definition def:pla-flow-sheet (Flow sheet) {lean="none: a definition of a kind of drawing, with nothing to prove"}
A **flow sheet** is a drawing of a plant in which each box is a step with a verb, and each arrow is something that goes from one place to another. It shows what is joined to what. It does not show where things stand.
:::

::: definition def:pla-stream (Stream) {lean="none: a definition, with nothing to prove"}
A *stream* is what goes along one arrow. It has a place where it starts and a place where it ends, and each is a box or the world outside. It has a number, and it has a name when the name helps.
:::

A stream is not a pipe. It can be juice in a pipe, cane on a belt, sugar in a lorry or steam that goes off into the sky. The number of a stream stands in a small diamond on the arrow. The numbers begin with the first thing that comes in and end with the last thing that goes out.

::: figure fig:pla-parts-of-a-flow-sheet {fig=t1-01-parts-of-a-flow-sheet width=1}
The parts of a flow sheet and their names. The table below the drawing has one column for each diamond.
:::

Four habits make a sheet easy to read for somebody else (@fig:pla-parts-of-a-flow-sheet):

- The main road goes from left to right. It is the way from the raw material to the product.
- What goes back runs over the top, against the main road.
- What leaves for good leaves up or down.
- Every arrow begins somewhere and ends somewhere. If one end is in the world outside, a word stands there.

The table under the sheet belongs to it. It has a column for each stream, a row for each substance, and the sum in the last row.

## A table from a drawing {#sec:pla-table-from-a-drawing}

::: example ex:pla-syrup (The table of an evaporator)
*The question.* 1000 kg of juice go into the evaporator of @fig:pla-three-views-evaporator, with 15.0 percent of sugar. The rest is water. The syrup that comes out has 65.0 percent of sugar. The third arrow is steam, and no sugar goes with steam. Fill the table. All of these are our round numbers.

*Column 1, the juice.* The sugar is
$$ \qty{0.150}{} \times \qty{1000}{kg} = \qty{150}{kg} , $$
and the water is the other 850 kg.

*Column 3, the syrup.* The sugar has only this one way out. So all 150 kg of it are in the syrup, and they are 65.0 percent of its mass. The whole syrup is
$$ \frac{\qty{150}{kg}}{\qty{0.650}{}} = \qty{230.8}{kg} , $$
and the water in it is 80.8 kg.

*Column 2, the steam.* It is the water that is left over:
$$ \qty{850}{kg} - \qty{80.8}{kg} = \qty{769.2}{kg} . $$

| Substance | 1 juice, kg | 2 steam, kg | 3 syrup, kg |
| ---------- | ---: | ---: | ---: |
| sugar | 150.0 | 0 | 150.0 |
| water | 850.0 | 769.2 | 80.8 |
| *sum* | 1000.0 | 769.2 | 230.8 |

*Look back.* The sums give a second check: $769.2 + 230.8 = 1000.0$. More than three quarters of the juice went into the air. A sugar mill is mostly a machine that gets rid of water.
:::

Did you see which number opened the lock? It was the sugar. It comes in by one arrow and leaves by one arrow, so its amount in the syrup is known at once. When you meet a new sheet, look for a substance that does the same.

## A drawing from a text {#sec:pla-drawing-from-a-text}

Plants are often described in words. Your work is to turn the words into a sheet. Take one sentence after the other, and draw no more than the sentence says.

::: example ex:pla-text-to-drawing (A waterworks in seven streams)
*The text.* "Water comes from a river. In the first basin a small amount of a salt solution is stirred into it, which makes the fine clay stick together in flakes. The cloudy water flows on into a wide, calm basin. There the flakes sink, and they are drawn off at the bottom as mud. The water from the top goes through a bed of sand, which holds back the last flakes. From time to time they are washed out of the sand. The clear water leaves for the town."

*First, underline the verbs.* Stirred into, sink, holds back. That is three boxes: *mix*, *settle*, *filter*.

*Then the ends.* What comes from outside? River water and the salt solution. What goes outside? Mud, the flakes from the filter, and clear water. That is five streams with one end in the world.

*Then what joins the boxes.* Cloudy water goes from the first to the second, and settled water from the second to the third. That is two more.

*Now give numbers.* 1 river water, 2 salt solution, 3 cloudy water, 4 mud, 5 settled water, 6 washed-out flakes, 7 clear water. The sheet is ready (@fig:pla-text-to-drawing).

*Look back.* Read the drawing aloud, without the text. "One and two are mixed and give three. Three settles into four and five." If your words give the story again, the sheet is good. And one thing you may miss: a real waterworks also makes the water free of germs. The text did not say so, and so the drawing does not have it.
:::

::: figure fig:pla-text-to-drawing {fig=t1-01-text-to-drawing width=1 interactive=pla-text-to-drawing}
The text about the waterworks in four short sentences, with its flow sheet. In the moving version each step takes one sentence and draws what it says.
:::

The steps of this waterworks are the usual ones for water from a river: flakes, settling, a filter, and then a step against germs [@wikipediawaterpurification2026].

## A good sheet and a bad one {#sec:pla-good-and-bad}

A drawing can be neat and still be wrong. @fig:pla-good-and-bad-sheet has the same waterworks twice.

::: figure fig:pla-good-and-bad-sheet {fig=t1-01-good-and-bad-sheet width=1}
The same waterworks, drawn badly above and well below. Find three faults before you read on.
:::

In the upper one an arrow leaves the calm basin and ends nowhere. Is it mud, or did somebody forget a box? Nobody can tell. Two streams have the number 3, so a table with a column "3" would be of no use. And one box says "basin 2". That is the name of a thing, and it hides what happens there.

There is a test that finds most faults in a minute. Put your finger on each box and ask three questions. Does something come in? Does something go out? Can everything that comes in also get out? The last one is the best. If salt comes into a box, and no arrow that leaves can carry salt, then the sheet is wrong, or the box fills with salt for ever.

::: figure fig:pla-check-find-the-fault {fig=t1-01-check-find-the-fault width=1}
For question 1 below. Three sheets of small plants, each with one fault.
:::

::: check chk:pla-flow-sheet
1. Each sheet in @fig:pla-check-find-the-fault has one fault. Find it, and repair it with one stroke or one word.
2. In @ex:pla-syrup, how would the table change if there were 2000 kg of juice? Can you do it without a new sum?
3. The text said "from time to time they are washed out of the sand". Which stream does this sentence give, and what needs to come in for it that the text did not say?
4. A friend draws the river on the right and the town on the left. Is the sheet wrong?
:::
