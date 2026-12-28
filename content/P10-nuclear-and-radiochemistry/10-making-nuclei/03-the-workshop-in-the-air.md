---
title: The Workshop in the Air
---

While you read this sentence, more than ten billion billion new carbon nuclei come into being in the air. Nobody orders them. They have been made for so long that they no longer grow in number. Why not?

## Carbon from the sky {#sec:mkn-carbon-from-the-sky}

Particles from space, most of them protons, fall on the air. High up they break nuclei and set neutrons free. In 1939 Serge Korff and others found them with counters at great heights: about two neutrons for each square centimetre of the Earth in each second [@nobellibby1960].

Where do they go? A neutron is not stable, but most of them are caught before they decay. Oxygen hardly takes them. Look at the masses again: a slow neutron cannot free an alpha particle from oxygen-16, for this costs 2.22 MeV. Nitrogen takes them. It is four fifths of the air, and with it the step goes down, by 0.63 MeV:
$$ {}^{14}_{7}\mathrm{N} + {}^{1}_{0}\mathrm{n} \to {}^{14}_{6}\mathrm{C} + {}^{1}_{1}\mathrm{p} . $$ {#eq:mkn-radiocarbon}

::: figure fig:mkn-sky {fig=p10-10-carbon-from-the-sky width=1}
The workshop. A fast particle from space breaks a nucleus high in the air. A neutron comes free, meets nitrogen, and a proton leaves. The carbon-14 finds oxygen and comes down as carbon dioxide.
:::

About one neutron in a hundred, a fast one, takes another way with nitrogen. It makes carbon-12 and a heavy hydrogen, tritium [@nobellibby1960]. The two sums hold there as well, and you will meet the reaction in the paper lab.

The carbon-14 becomes carbon dioxide, and plants take it up (@fig:mkn-sky). What S13 and Chapter 7 do with it is the reading of old things (@sec:dec-carbon). Here we ask only: how much of it is there?

## A tap and a drain {#sec:mkn-tap-and-drain}

Two things happen to the stock. The sky adds $R$ nuclei in each second, always about the same number. The decay takes away $\lambda N$ in each second, the more, the more there are. You know this picture from the bath of Chapter 3 (@fig:clk-bath), but in @fig:mkn-bath the tap never gets weaker.

::: figure fig:mkn-bath {fig=p10-10-bath-with-tap-and-drain width=1}
A tap with a steady stream and a drain at the bottom. When there is little water, little runs out, and the level climbs. The higher it stands, the more runs out. At one level both streams are equal, and there it stays.
:::

There is no need for a computation to find the end. The stock stops growing when loss and gain are the same, $\lambda N = R$. So the limit is
$$ N_\mathrm{lim} = \frac{R}{\lambda} = R\,\tau , $$ {#eq:mkn-limit}
the rate times the mean life (@eq:clk-mean-life). *A stock is a stream times a time to stay.* It is the same for people in a waiting room.

How does one get there?

::: derivation der:mkn-stock (The stock at any time) {lean="none: a linear equation of the first order, solved in F1"}
**What we want.** The number $N$ at the time $t$, when nothing is there at the start and $R$ is constant.

**Step 1. The account.** In each moment
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = R - \lambda N . $$

**Step 2. Look at what is missing.** Let $x = R/\lambda - N$ be the distance to the limit. When $N$ grows, $x$ shrinks by as much, so
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -(R - \lambda N) = -\lambda x . $$

**Step 3. You know this one.** The distance falls like a sample that decays, $x = (R/\lambda)\,\mathrm{e}^{-\lambda t}$, since at the start $x = R/\lambda$ (@law:clk-exponential).

**Step 4. Back to $N$.** Take the distance from the limit:
$$ N(t) = \frac{R}{\lambda}\left(1 - \mathrm{e}^{-\lambda t}\right) . $$ {#eq:mkn-stock}

**What we took for granted.** The rate $R$ does not change, and nothing but the decay takes nuclei away.

**Check.** At $t = 0$ it gives 0. For a short time $1 - \mathrm{e}^{-\lambda t}$ is nearly $\lambda t$, and $N = Rt$: at first nothing is lost. After a long time it gives @eq:mkn-limit.
:::

What decays is the *distance to the limit*, and it has the half-life of the nuclide. So you need no exponential to say how far the filling is (@fig:mkn-limit).

::: example ex:mkn-limit (Is another half-life worth it?)
*The question.* Which share of the limit is there after one, two, three and four half-lives?

*Guess first.* After one half-life half, after two all of it?

*Work.* After one half-life the distance is a half, so the stock is 50 percent. After two the distance is a quarter: 75 percent. After three it is an eighth: 87.5 percent. After four 93.75 percent.

*Look back.* The first half-life brings 50 percent, the fourth one 6. After seven half-lives 99 percent are there, and the rest of the time brings one more.
:::

::: figure fig:mkn-limit {fig=p10-10-up-to-the-limit width=1 interactive=up-to-the-limit}
The stock against time, in half-lives, with a steady rate of making. The dashed line is what there would be if nothing decayed. On the website you can move the time and see the two streams. A model with @eq:mkn-stock.
:::

::: misconception mis:mkn-twice-as-long (Twice as long gives twice as much)
*Why people think so.* It is true for bricks, for bread and for each thing that lasts.

*What is wrong* (@sec:mkn-tap-and-drain). It holds only at the beginning, while hardly anything decays. Later more and more of the new nuclei only replace those that are lost.

*A test.* Compare the time with the half-life. Below a tenth of it, twice the time gives nearly twice the stock. Above five half-lives, twice the time gives nothing that you could see.
:::

::: check chk:mkn-longer-or-not
@fig:mkn-check-longer shows the filling for two nuclides, P and S. Both are made with the same rate. The half-life of P is 2 hours, that of S is 20 hours.

1. After ten hours, for which of them is another ten hours worth it?
2. Of which one is there more in the end, and by which factor?
3. Which one has more decays in a second in the end?
:::

::: figure fig:mkn-check-longer {fig=p10-10-check-longer-or-not width=1}
For @chk:mkn-longer-or-not. The numbers are invented.
:::

## Sixty tonnes that nobody made {#sec:mkn-sixty-tonnes}

Now to the sky. Carbon-14 has the half-life 5700 years [@iaealivechart2026], so its mean life is 8220 years. The sky has done its work for a much longer time. The limit has been reached long ago.

::: example ex:mkn-stock-of-the-air (How much carbon-14 is on the Earth?)
*The question.* If 2.0 nuclei are made in each second above each square centimetre, how much is this in a year for the whole Earth, and how large is the stock?

*Guess first.* Tonnes in a year? Grams?

*Work.* The Earth has $5.1 \times 10^{18}$ cm², so $1.02 \times 10^{19}$ nuclei come in each second. A year has $3.156 \times 10^{7}$ s. This gives $3.22 \times 10^{26}$ nuclei in a year, or 535 mol. With 14.0 g/mol it is 7.5 kg.

The stock is the stream times the mean life: 7.5 kg in a year for 8220 years are 62,000 kg, or 62 t.

*Look back.* In each year 7.5 kg are made *and* 7.5 kg decay. A few lorries could carry all the natural carbon-14 of the world, and it is in every leaf.
:::

How can one test such a number? Libby did it with a sum. The carbon that takes part in the exchange, in the sea, in the air and in everything that lives, is about 8.5 g for each square centimetre of the Earth. At the limit as many nuclei decay as are made: two in each second, 120 in a minute. They are spread over 8.5 g. So a gram of living carbon should show $120/8.5$ = 14 decays in a minute. He measured living matter from many places, and he found this number [@nobellibby1960].

Look at what went into this. Counters high in the air counted neutrons, somebody estimated the carbon of the sea, and a counter in a laboratory looked at wood. The three met within about 10 percent. *A stock was predicted from a rate, and it was there.*

Newer models of the sky give 1.64 or 1.88 nuclei in place of 2.0 [@wikipediacarbon142026]. With 1.88 the year brings 7.0 kg and the stock is 58 t. We keep Libby's round number for the sums of this chapter, and we write "about". And people have added to the stock since, with the tests of bombs in the air. Chapter 14 follows that.
