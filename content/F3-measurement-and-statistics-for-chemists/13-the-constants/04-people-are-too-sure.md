---
title: People are too sure
---

Back to the fifteen distances of @fig:con-opening. Each came with a lower and an upper limit, and only two of these bars hold the length of today. You chose one of three answers. Now we can test them.

First a warning about the word "limits". The table does not say what each author meant by it. Some may have meant one standard uncertainty to each side. Then honest limits hold the true value in 68 of 100 cases. Others may have meant that the value is almost surely inside, and then it should be 95 or more. We take the first reading, because it asks less of them.

::: example ex:con-sun (How many of the fifteen should hold?)
The limits of a result go one standard uncertainty to each side. How many of fifteen such bars should hold the true length? And how much too short were the bars?

*Expected.* $15 \times 0.68 = 10.2$, so about ten. You cannot expect exactly ten, as you cannot expect exactly half of your coins to show heads. But eight or twelve would be nothing special.

*Found.* Two. If the limits were honest, two or fewer would come about once in 50,000 such lists.

*How much too short?* Give the distance from the true length in half widths of the bar, as in @fig:con-limits-that-fail. If you put the fifteen numbers in order, the tenth is 4.6, and so is the eleventh. So all the bars would have to be 4.6 times as long, and then eleven of them would hold.

*Look back.* We needed the true value for this test. For most quantities in chemistry nobody has it. That is what makes this old table so useful.
:::

::: figure fig:con-limits-that-fail {fig=f3-13-limits-that-fail width=1}
The distance of each result from the length of today, measured with its own limits. Each step of the scale is a factor of ten. Data: [@youden1984, Table 16], [@sibrochure2019, Table 8].
:::

There is a second test, and it does not need the truth. Take two honest results with bars of the same length. The second lies inside the bar of the first in 52 of 100 cases, and more often if the second is much better. So of the fourteen results that came after another one, about seven should lie inside. Not one did (@fig:con-honest-people).

::: figure fig:con-honest-people {fig=f3-13-honest-people width=1}
What honest limits would do, if they go one standard uncertainty to each side, and what the limits of the table did. Computed from [@youden1984, Table 16].
:::

## Three answers {#sec:con-three-answers}

*The old astronomers did not work with care.* Look at @fig:con-misses-and-limits. From the first five results to the last five, the mean distance from the truth fell from 201 to 83 thousand kilometres. The work became more than twice as good. But the limits became nine times narrower. So the best equipped people were wrong by the largest number of their own bars. Care is not what was missing.

::: figure fig:con-misses-and-limits {fig=f3-13-misses-and-limits width=1}
The results became better, but the limits shrank much faster. Computed from [@youden1984, Table 16].
:::

*The distance to the Sun has changed.* The list has three results of 1961. Two of them are 92.960 and 92.956 million miles, and the third is 92.813, some 230,000 km less. The Sun cannot do that in one year.

So the third answer is left. Everybody wrote down what they had thought of, and the trouble came from something else. What was it? For three of the fifteen results we know the story.

## An echo that was not there {#sec:con-an-echo}

In February 1958 a group at Millstone Hill in the USA sent pulses of radar to Venus. The time until the echo comes back gives the distance to Venus, and from it follows the distance to the Sun. The echo is far weaker than the noise of the receiver, so a computer had to add up many pulses. Four records were good enough to use. Two of them showed nothing. The other two had one peak each, but the two peaks were 2.2 thousandths of a second apart [@butrica1996, pp. 32 and 42].

An echo from Venus should come at one time and not at two. Many years later one of the two men who had led the work said how they dealt with it. They "did a little wishful thinking" and moved one peak on top of the other [@butrica1996, p. 42]. @fig:con-two-peaks shows how good that looks. The result was 149,467,000 km, or 92.874 million miles, with limits of 0.001 to each side. It was in the newspapers. It was 130,000 km too small.

::: figure fig:con-two-peaks {fig=f3-13-two-peaks width=1}
Two noisy records, each with one peak. If you move the second one until the peaks meet, their sum looks like a clear echo. The records are invented; the 2.2 ms are from [@butrica1996, p. 42].
:::

The next chance came in September 1959, and a second group tried it at Jodrell Bank in England. That is just what we asked for in the last section: other people, another telescope. They found 92.876, and this agrees with 92.874.

But their equipment could not search everywhere. They had to tell it where to look, and they chose the value of 1958. They had something that looked like an echo but could have been noise. Visitors were expected, and there was great pressure to have a result. They decided that it was an echo [@butrica1996, p. 35]. So the second result was no new road at all. It shared something with the first one, and it was not an instrument. It was the *expected answer*.

In 1961 three groups had better radar: one in California, and again those of Millstone Hill and Jodrell Bank. Now the echo was clear. The three first results lay within 3000 km of each other, and more than 130,000 km above the old value [@butrica1996, pp. 42 to 44].

A fourth group, in the Soviet Union, did not agree. In May 1961 its value stood in the newspapers, 149,457,000 km, close to the false one of 1958. (The number in our list is lower still, and we do not know why.) Later Vladimir Kotelnikov, who had led the work, gave the reason: random noise had been taken for the echo. The group went through its tapes again and found 149,598,000 km, like the others [@butrica1996, pp. 45 and 46].

::: remark rem:con-not-fools (These were not bad scientists)
It would be easy to laugh. But the people of 1958 did what nobody had done before, with a signal that hardly stood out of the noise. And we know the story only because they checked their own tapes again and told how it had been. In most laboratories such a story is never told.
:::

## Why bars are too short {#sec:con-why-bars-are-short}

Take the two causes one by one, because you will meet both.

*A budget has only the lines that somebody thought of.* The authors knew their scatter and wrote it down. Nobody has a line "the peak is not an echo". What you have not thought of gives you no feeling of doubt. So a budget is always a lower limit of the uncertainty.

*We stop searching when the result looks right.* Suppose that you titrate a vinegar whose label says 5 percent. You find 6.1. You check the burette, the standard solution and the sum, and you find a mistake. The next day you find 5.1, and you write it down and go home. There may be as many mistakes in this result as in the other one, but nobody has searched for them. So results that agree with what we expect get through more easily, and the next person expects them even more. @fig:con-when-the-search-stops shows how such a search moves the results of a hundred people.

::: figure fig:con-when-the-search-stops {fig=f3-13-when-the-search-stops width=1}
**Simulated.** One hundred people titrate a vinegar with 5.4 percent of acid, and the label says 5. Half of all titrations have a mistake in them. Above, everybody does the work a second time and reports the second result. Below, only people who are more than 0.3 from the label do it again, up to three times.
:::

This is not a fault of astronomers, or of the year 1958. One study collected 41,000 results for 3200 quantities and compared them in pairs [@bailey2017, Table I]. It asked how often two results are more than two uncertainties apart. For honest bars this happens in 5 of 100 pairs. @fig:con-two-disagree has the answers.

::: figure fig:con-two-disagree {fig=f3-13-two-disagree width=1}
Two results for the same quantity should seldom be more than two of their joint uncertainties apart. They are so three to seven times as often as they should be. Data: [@bailey2017, Table I].
:::

The last bar is the one for a chemist. Here one sample was divided and sent to many laboratories, and chemical analysis is one of the fields. No laboratory knew the right answer, or what the others had found. So nobody could move towards it. And there the disagreement is largest. The other fields may look better partly because their people knew what to expect.

## What you can do {#sec:con-what-you-can-do}

You cannot write down what you have not thought of. But you can arrange your work so that it has a chance to show itself.

- *Write your result and its uncertainty down before you look at the value in the table.* After that you may search for mistakes, but say that you did.
- *Search as hard when it fits as when it does not.* Decide on the checks before the measurement, and do all of them each time.
- *Ask what a second result shares with the first.* The bottle, the instrument, the program, and also the expected answer.
- *Keep the list of your old results.* When a better value is known, count how many of your bars held it. This is the only test of your bars that nobody can argue with.

And one thing you should not do: make every bar five times longer, only to be safe. A bar that is too long is wrong too. It hides differences that are real, and nobody can use it. The aim is that about two of three hold. If *all* your bars hold, you are not sure enough.

::: check chk:people-are-too-sure
1. A laboratory has published 40 results, each with one standard uncertainty. Better values are known now, and 38 of the 40 bars hold them. Is this good?
2. Two results are 5.02(3) and 5.10(4). How many of their joint uncertainties are they apart?
3. Why was the result of 1959 not a test of the result of 1958?
4. You find 6.1 percent where the label says 5.0. You search and find a mistake. What do you owe to the result of 5.1 that you find the next day?
:::
