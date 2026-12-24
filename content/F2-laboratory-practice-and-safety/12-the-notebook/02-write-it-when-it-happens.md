---
title: Write it when it happens
---

The display shows 12.6 g. Your hands are wet, and the notebook lies on the other table. A paper towel is right here.

## The paper towel {#sec:nbk-paper-towel}

You know how this ends. @fig:nbk-paper-towel shows it anyway.

::: figure fig:nbk-paper-towel {fig=f2-12-paper-towel width=1}
Two ways from the display into the book. On the upper one the number has four chances to get lost.
:::

Nobody on the upper way was lazy. The number *was* written down at once. It was written in a place that nobody keeps.

There is a reason to be strict here. Most things in a laboratory can be done again. You can weigh a second time, as long as the dish is still there. But by the evening the dish is washed. From then on the only trace of that moment is what stands on paper.

So the book lies where the work is, open, with a pen on it. If a wet hand makes a blue spot on the page, that is a good spot.

## What the display said {#sec:nbk-raw}

Say that the towel stays dry. It says 12.6, and the evening page says "Salt: 12.6 g". Is anything wrong with that? It has a number and even a unit.

It is not what the display said. The display knew nothing about salt. It said that whatever stood on the plate was 12.6 g, and on the plate stood salt *and a dish*. The writer did a small piece of thinking on the way to the page, and it was wrong.

::: definition def:nbk-raw-data (Raw data) {lean="none: a definition, with nothing to prove"}
**Raw data** are the first record of what a display or an eye gave. They have the value with all its digits, the unit, the tool, and what exactly was measured, and they come before any sum.
:::

The rule for the page follows from this. The raw value goes on the left. The sum goes on the right, and it says what it was made from. @fig:nbk-raw has both.

::: figure fig:nbk-raw {fig=f2-12-raw-and-worked-out width=1}
The left side holds what the displays gave, and the right side holds what was worked out from it.
:::

What is the left side good for, if the right side has the answer? You find out on the day when the answer is wrong.

::: example ex:nbk-lost-tare (The lost dish)
Two people took apart the same mixture of 32.0 g. Both write in the evening: sand 19.8 g, salt 12.6 g, clips 2.0 g. Then they add up:

$$ \qty{19.8}{} + \qty{12.6}{} + \qty{2.0}{} = \qty{34.4}{g}. $$

That is 2.4 g more than they had at the start. Mass does not come from nowhere, so one line is wrong. But which one?

*The first page* has the three results and nothing else. The sand could be wet. The clips could have been weighed with the magnet. The salt could have been weighed with something under it. Each of the three is possible, and the page cannot choose. The work has to be done again.

*The second page* has the raw lines: "dish, empty 3.0 g" and "dish + salt 12.6 g". Now the mistake shows itself. The salt is

$$ \qty{12.6}{} - \qty{3.0}{} = \qty{9.6}{g}, $$

and the sum is $19.8 + 9.6 + 2.0 = \qty{31.4}{g}$. That is a little less than 32.0 g, as it should be when some grains stay behind.

Both people made the same mistake. One of them could repair it, a week later, with a pen.
:::

::: pitfall pit:nbk-result-is-data (The result is the data)
It is tempting to write only the result, because that is what everybody asks for. But a result is a raw value and a thought. If the thought was wrong and the raw value is gone, both are lost. Keep the raw value, and the thought can be repaired at any time.
:::

What if you press the button for the tare, and the scale takes the dish away by itself? Then the display does show 9.6 g, and that is the raw value. Write next to it "tared with the dish". Otherwise somebody takes the dish off a second time.

## A zero that was measured {#sec:nbk-zero}

Raw also means *all the digits*. The display shows 5.00 g, and it is easy to write "5 g". Two zeros less, what is the harm? Compare the two bands in @fig:nbk-digits.

::: figure fig:nbk-digits {fig=f2-12-digits-that-count width=0.8}
What an entry says about the mass. With one zero the true value can lie anywhere in the wide band, and with two zeros in the narrow one.
:::

"5.0 g" says that the scale would have shown 5.1 or 4.9 if the mass had been a little different. It leaves open everything from 4.95 to 5.05 g. "5.00 g" leaves open only 4.995 to 5.005 g, ten times less. The second zero is not a decoration. It is a measurement, somebody paid for the better scale to get it, and it costs one stroke of the pen.

The other direction is wrong too. If the kitchen scale shows 5 and you write 5.00, you have made up two digits.

## One line through it {#sec:nbk-strike}

Now the thing that everybody does. You read the display, you write "16.2 g", you look again, and it says 12.6. The numbers changed places on the way from the eye to the hand. What now?

The hand goes to the eraser, or makes a thick 1 and 2 on top of the 16. Go through @fig:nbk-strike before you let it.

::: figure fig:nbk-strike {fig=f2-12-strike-do-not-erase width=1 interactive=strike-do-not-erase}
A wrong number and its repair. In the moving figure you can also choose the eraser, and count what a reader asks a year later.
:::

One line, so that the old number can still be read. The new one beside it, not on top. Then a few words: why, when, who. That takes ten seconds.

But why keep a number that is wrong? Look at the two pages a year later, in @fig:nbk-erased.

::: figure fig:nbk-erased {fig=f2-12-erased-and-struck width=1}
The same mistake and the same new value. Only one of the two pages can still explain itself.
:::

The left page has a secret. Perhaps it is harmless. Perhaps the first number was right, and somebody wanted a better one. The reader cannot know, and from now on trusts the other numbers on that page a little less too. On the right there is no secret. Everybody mixes up digits.

There is a second reason. Sometimes the *correction* is the mistake. You strike out a value because it does not fit, and three weeks later you understand that it was the only true one. If you can still read it, you have it back.

Look once more at the pages of Marie Curie in @fig:nbk-curie-spread. On the right one some numbers were written over with others, and we cannot read what stood below. It happened to her too.

::: example ex:nbk-factor-of-ten (Ninety percent gone?)
A student cleans 2.60 g of a white solid by letting it crystallise. The page ends with "yield 0.25 g". That would be

$$ \frac{\qty{0.25}{}}{\qty{2.60}{}} = \qty{0.096}{} = \qty{9.6}{}\,\%. $$

Nine tenths of the substance lost? But the heap in the dish looks almost as large as before. Before anybody pours it away, there are two raw lines to look at: "dish, empty 31.42 g" and "dish + crystals 33.92 g". So

$$ \qty{33.92}{} - \qty{31.42}{} = \qty{2.50}{g}, \qquad \frac{\qty{2.50}{}}{\qty{2.60}{}} = \qty{0.962}{} = \qty{96.2}{}\,\%. $$

Almost nothing was lost. The pen put the point in the wrong place. The student draws one line through 0.25, writes 2.50 beside it, and adds: "point misplaced, see the raw lines".
:::

## The clock knows more than you {#sec:nbk-times}

One field costs nearly nothing, and most people leave it out: the time, in the margin, at each step. On most days nobody will need it. Then a filtration takes the whole morning, and you want to know why. @fig:nbk-times has the page of such a morning.

::: figure fig:nbk-times {fig=f2-12-time-in-the-margin width=1}
A slow morning. The bars are worked out from the times on the page. The long red bars are the times when the water ran through the paper.
:::

From 10:02 to 11:39 there are 97 minutes. For $35 + 27 + 25 = 87$ of them the student stood there and watched water drip. The memory would say "it took ages" and blame the rinsing. The page says that it was slow from the first drop, and the line at 10:08 has a likely reason. All of the sand went onto the paper together with the water, and the fine grains closed the holes.

She did not know at 10:08 that this line would matter. That is the point of writing times. You cannot know in advance which one you will need.

## This was not planned {#sec:nbk-surprise}

And what happens to the things that do not fit into any field? A sound, a smell, a colour that should not be there, sand in the clean dish. These are the lines that get lost first, because one is ashamed of them, or in a hurry. Give them a box of their own, as in @fig:nbk-surprise.

::: figure fig:nbk-surprise {fig=f2-12-surprise-box width=0.8}
The box for a surprise, filled in for the leaking filter of the hour with sand and salt.
:::

Fill it in *before* you know what it means. If you wait until you understand the surprise, you will write down only the part that fits your explanation. The last line is for the explanation, and it may be wrong.

Sometimes the box turns out to be the only interesting thing on the page.

## Five words and a sketch {#sec:nbk-sketch}

How did the funnel stand? You can write a paragraph about it, or you can draw for one minute. @fig:nbk-sketch has both.

::: figure fig:nbk-sketch {fig=f2-12-sketch-of-a-set-up width=1}
The same set-up as a sketch and as a paragraph. Try to find in the paragraph how far the end of the tube is from the liquid.
:::

The sketch is not pretty, and it has five words. But it shows something that nobody would think of writing: how high the water stood, how far the paper reached, where the tube ended. If the filtrate is cloudy tomorrow, one look at the sketch tells whether the water could have run over the edge.

Would a photograph not be better still? It is faster, and it is honest. Yet it has a weakness of its own, and @fig:nbk-photo shows it.

::: figure fig:nbk-photo {fig=f2-12-photo-is-not-enough width=1}
Two photographs of one dish, drawn here. A ruler and a small card make the difference.
:::

A white heap in a dish. Salt, sugar, sand? In April or in June? As large as a coin or as a plate? In a folder with nine hundred photographs the left one is worth nothing after a month. The right one needs a ruler, and a card with the page number. Then write the name of the photograph on the page too, so that the way goes in both directions.

## When it would have mattered {#sec:nbk-undated}

All of this may sound like good manners. Think back to @sec:rsk-january-2010, where a group had a limit of 100 mg that was only spoken. In the month before the accident they made batches of 50 to 300 mg, and then one of about 10 g. The investigators also looked at the notebooks, and @fig:nbk-undated has what they found [@csb2011].

::: figure fig:nbk-undated {fig=f2-12-undated width=1}
On the left is what the report of 2011 says about the notebooks. The two other columns are ours. They say what an ordinary line could have done.
:::

Could a date and a mass have prevented this accident? Nobody can say so. But imagine the pages with both on every line, 50 mg, then 300 mg, and somebody who reads them on Friday. That person has a question to ask on Friday, and not after the accident. A notebook does not stop anything. It lets another person see in time.

::: check chk:nbk-write-it-now
1. The display shows 7.30 g, and the page says "7.3 g". What did the writer throw away?
2. A page has these lines: "beaker 48.2 g", "beaker + powder 53.9 g", "powder 6.7 g". Which line is wrong, and what does the page look like after the repair?
3. On Monday you see that a line from Friday says "added 25". You are sure that it was millilitres. What do you write, and where?
4. Somebody takes a photograph of the display and writes nothing. Is the photograph raw data? What is missing?
5. Look at @fig:nbk-times again. The student hopes to save an hour next time. Which step should she think about, and which one is not worth a thought?
:::

Your page is now honest, and it is hard to read. It has lines struck out, times, a sketch and a surprise. Nobody else will read ten such pages to learn one number. The next section is about the way from the page to a sentence that you can say aloud, and about the way back.
