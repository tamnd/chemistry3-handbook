---
title: An hour after cake
---

It is four o'clock, and there is cake. At five past four the plate is empty. For you, the cake is over. On your teeth it has only begun, and at half past four it is still going on.

## The film that is always there {#sec:tee-film}

A dentist polishes a tooth until nothing is on it. Within a minute, proteins from the saliva have covered it with a skin of 10 to 20 nm [@enax2026]. In this skin bacteria settle, then others settle on them. After some hours there is a soft living film, the [dental plaque]{.idx}. You feel it with your tongue in the morning.

::: figure fig:tee-film {fig=e1-03-film-on-a-tooth width=1}
A living film on enamel. Sugar and acids are small and pass between the bacteria. The saliva outside takes the acid away, but it reaches the bottom of a thick film late.
:::

The film is wet, and small molecules go through it. Sugar goes in. Acids come out, and on the other side they go into the enamel. So the pH that counts for the tooth is the one *under* the film, and not the one of your drink or of your saliva.

## Four actors, and sugar is not the one that bites {#sec:tee-actors}

Think of a tooth in a glass of sugar water, with no life in it. Sugar is no acid, and it does not dissolve this mineral. The tooth can stand there for days. Still, everybody says that sugar makes holes. What is missing in the glass?

@fig:tee-four-actors has the full cast. Sugar feeds bacteria. The bacteria live on it as you live on bread, and they do it without air at the bottom of the film. What they give off is acid, most of all lactic acid, which you know from sour milk. The acid takes the mineral. No sugar, no food for the bacteria; no bacteria, no acid; no acid, no hole.

::: figure fig:tee-four-actors {fig=e1-03-sugar-is-not-the-acid width=1}
Sugar, bacteria, acid, mineral. Each arrow is one place where the chain can be broken, and what breaks it stands below.
:::

For a sugar such as glucose the bookkeeping is short. One molecule gives two of lactic acid:

$$
\ce{C6H12O6 -> 2 C3H6O3}.
$$ {#eq:tee-lactic}

There are six carbon atoms on each side, twelve hydrogen atoms and six oxygen atoms. Nothing comes from the air. That is why it also works in the deepest corner between two teeth, where no air comes.

Starch does it, too, more slowly. Saliva cuts it into sugars, and a cracker that sticks between the teeth stays there longer than a drink does.

::: definition def:tee-demineralization (Demineralization) {lean="none: a definition, with nothing to prove"}
The loss of mineral from a tooth or a bone, ion by ion, into the water around it is called **demineralization**. When ions come back and the crystals grow again, it is called remineralization.
:::

## Reading the curve {#sec:tee-curve}

How far does the pH fall, and for how long? Dentists call the answer the Stephan curve, after an author of the 1940s [@enax2026]. @fig:tee-curve shows newer points. Sixteen adults rinsed their mouths for one minute with 15 mL of a sugar solution, 10 % sugar. Every few minutes a little of the film was taken from the teeth and its pH was measured [@mankar2024].

::: figure fig:tee-curve {fig=e1-03-the-curve-after-sugar width=1}
The pH of the film on the teeth after one minute with sugar water. The three points are what a study of 16 adults gives in words: 7.0 at the start, 5.1 after 7 minutes, and 5.5 crossed at minute 12 [@mankar2024]. The line between them is ours. In the grey band, below 5.5, a tooth usually loses mineral. It is a band and no wall, and @sec:the-mineral-goes-both-ways says why.
:::

Read it in three steps.

**The fall.** The mean pH at the start was 7.0. Seven minutes later it was at its lowest, 5.1. This is a difference of 1.9, so the film had $10^{1.9} \approx 80$ times as many hydrogen ions as before.

**The turn.** By then the sugar is used up or washed away. The bacteria go on, but slower than the saliva takes the acid away.

**The way back.** At minute 12 the mean crossed 5.5 again. After 30 minutes it had still not reached the value of the start.

In our line the film is below 5.5 from about minute 4 to minute 12. This is about eight minutes. Another line through the same points gives six to nine. Mind what it is: a rinse with water that has sugar in it, over after a minute. Cake sticks. A computer model with sugar in the mouth for two minutes has the pH below 5.5 for about forty minutes [@enax2026]. The shape is the same, the times are not.

## One cake or ten sweets {#sec:tee-ten-sweets}

Now a question for a birthday. Anna eats ten sweets at once. Ben eats the same ten sweets, one each quarter of an hour. Whose teeth lose more?

The amount of sugar is the same. So it looks like a tie. But bacteria do not need ten sweets to make the pH fall. One is enough. Ten at once give one fall. Ten in a row give ten.

::: example ex:tee-ten-sweets (Minutes below the line)
We take the curve of the sugar rinse for each sweet, with 8.2 minutes below 5.5. That is a model. The time of one fall may be six to nine minutes, and we keep the tenth only so that you can check the sums. Real sweets last longer, and that makes all the times longer.

**Anna.** One fall: 8.2 minutes.

**Ben.** Fifteen minutes are longer than 8.2 minutes, so the pH is back over 5.5 before the next fall begins. It is not back at 7 yet, so the next fall starts lower. Our model leaves that out. Ten falls: $10 \times 8.2 = 82$ minutes.

**One each minute.** What about ten sweets with one minute between them? The falls run into each other. The first begins, and the tenth begins nine minutes later: $9 \times 1 + 8.2 \approx 17$ minutes.

Ben has ten times as many minutes as Anna, with the same sugar.
:::

::: figure fig:tee-ten {fig=e1-03-cake-or-ten-sweets width=1 interactive=snack-planner}
The same ten sweets, all at four o'clock or one each quarter of an hour. At the right stand the minutes below pH 5.5. The curve of one sweet is that of @fig:tee-curve. On the website you choose the number and the gap.
:::

So "how often" counts more than "how much". A glass of juice with a meal is one fall. The same juice in a bottle that a small child sucks for hours is an afternoon like Ben's.

::: figure fig:tee-day {fig=e1-03-a-day-of-meals width=1}
A day with three meals, and the same day with four snacks between them. The curve is the model of @fig:tee-curve with each fall as long as that of the rinse, so the times are too short for real meals. The number of falls is what you can compare.
:::

## Why saliva counts {#sec:tee-saliva}

What brings the pH back? Your mouth makes saliva all day, and more when you chew. @fig:tee-saliva shows its three jobs. It washes sugar and acid down. It takes up hydrogen ions, because it has hydrogencarbonate in it, the ion of baking soda:

$$
\ce{HCO3-(aq) + H+(aq) -> H2O(l) + CO2(aq)}.
$$ {#eq:tee-buffer}

And it brings calcium and phosphate, the ions of the mineral itself. The first two jobs stop the loss. Only the third one can put something back.

::: figure fig:tee-saliva {fig=e1-03-why-saliva-counts width=1}
Three jobs of saliva: it washes, it takes up acid, and it brings the ions that the mineral is made of.
:::

People whose mouth stays dry, for example because of a medicine, get more holes [@enax2026]. They need not eat more sugar than others. What they lack is the way back. This is no reason to stop a medicine. The one to ask is the doctor or the dentist.

::: check chk:an-hour-after-cake
1. Which of the four actors in @fig:tee-four-actors takes the mineral?
2. At its lowest point the pH in @fig:tee-curve is 5.1 and at the start it is 7.0. About how many times more hydrogen ions is that?
3. Somebody drinks one sweet drink in two minutes, and somebody else the same drink in small sips during two hours. Whose teeth have more minutes in the grey band, and why?
:::
