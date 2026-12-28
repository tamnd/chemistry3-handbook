---
title: Gone Is Not Gone
---

Somebody puts one gram of a substance into a pond. A week later a chemist takes a glass of the water, and the instrument shows nothing. "It is gone," says the newspaper. Is it?

## Four ways to be missing {#sec:dgr-four-ways}

::: figure fig:dgr-four-jars {fig=t3-08-stuck-thinned-changed-gone width=1}
Four jars. In all of them the instrument finds nothing in the water, or nearly nothing. Only in the last one the carbon has left as carbon dioxide.
:::

- *Stuck.* The molecule sits on the mud, whole. When the mud is stirred up, or an animal eats it, it is back.
- *Thinned.* The pond is large, or the wind has carried it off. Each litre has less than the instrument can see. The gram is still a gram.
- *Changed.* The molecule has lost a piece and has another name now. An instrument that looks for the old one finds nothing.
- *Gone.* The carbon is carbon dioxide or part of living cells. The hydrogen is water. No piece is left that anybody has to think about.

E2 asked a shorter question, "taken apart, or gone away?" (@sec:mvl-range). For a designer the third case matters just as much.

People who make tests know the trap. The law on washing substances has a note on the method that measures dissolved carbon. It can give the *removal*, it says, and not the breakdown to the end [@eudetergents2004]. A review of studies on washing molecules came to the same point. In several papers one could not say whether the signal fell because the molecule was broken down or because it stuck to the microbes [@cierniak2020].

The way out is a balance, as always in this volume. Write down where each carbon atom is:
$$ \text{put in} = \text{gas} + \text{new cells} + \text{stuck} + \text{pieces} + \text{unchanged} + \text{not found}. $$ {#eq:dgr-carbon-balance}
The last term is the honest one. If a report has no line "not found", ask for it.

"Ninety-five percent removed" is a sentence on the water. A sewage works has two ways out, the river and the sludge, and what sticks leaves with the sludge. Where the sludge goes to a field, the substance goes with it.

## The place and the temperature {#sec:dgr-place}

::: remark rem:dgr-place-belongs-to-it (The place belongs to it)
A half-life without a place and a temperature is half a number. "Five days" means nothing. "Five days in the water of a river at 20 °C, with air" is a result.
:::

For the straight tail a report gives half-lives of 3.4 to 13.8 days in samples of sea water from the coast of Spain [@oecdlas2005]. One molecule, one sea, and a factor of four.

::: example ex:dgr-five-days-of-river (Five days down the river)
A river needs five days from a town to the sea. Four substances flow with it. Their half-lives in this water are 1, 5, 28 and 180 days. How much of each reaches the sea?

A guess first: the one with 28 days has a half-life much longer than the trip. So most of it?

The share that is left after the time $t$ is $(1/2)^{t/t_{1/2}}$ (@sec:fas-first-order).

| Half-life | $t/t_{1/2}$ | Left after five days |
| ---: | ---: | ---: |
| 1 day | 5 | 3 percent |
| 5 days | 1 | 50 percent |
| 28 days | 0.179 | 88 percent |
| 180 days | 0.028 | 98 percent |

*Look back.* A half-life of 28 days sounds short beside a year. For this river it is nearly the same as "stays". What counts is not the half-life. It is the half-life *beside the time of the trip*.
:::

::: figure fig:dgr-river {fig=t3-08-dgr-river-after-five-days width=1 interactive=dgr-river-after-five-days}
What is left on the way down the river, for the four half-lives of @ex:dgr-five-days-of-river. In the moving figure you choose the half-life at 20 °C and the temperature of the water.
:::

::: example ex:dgr-cold-river (The same river in winter)
At 20 °C a substance has a half-life of 5 days. The river has 10 °C in autumn and 5 °C in winter. How long does it last then, and how much reaches the sea after five days?

Take the rule of thumb that the rate doubles for ten degrees. Then
$$ t_{1/2}(\theta) = t_{1/2}(20\ °\mathrm{C}) \times 2^{(20\,-\,\theta)/10}, $$ {#eq:dgr-cold}
where $\theta$ is the temperature in °C. This gives 10 days at 10 °C, and $5 \times 2^{1.5} = 14$ days at 5 °C. After five days 50, 71 and 78 percent are left.

*Look back.* The summer number was one half, the winter number is more than three quarters. Near freezing the rule gets worse, because some microbes stop. So the true winter number may be higher.
:::

The same is true for things that one can hold. A study hung bags in the air, buried them in soil and sank them in the sea [@napper2019]. Volume E2 tells the story (@sec:pop-same-bag). For a designer it is a warning. The bag had a weak place in its chain. In one place there was somebody with the right tool, in another place there was not.

::: figure fig:dgr-one-bag {fig=t3-08-one-bag-four-places width=1}
One kind of bag, the compostable one, and four clocks. Three of them were measured. The fourth place is the one that the bag was made for, and the clock there shows what the European rule asks [@wikipediabiodegradation2026].
:::

## The daughter that stays {#sec:dgr-daughter}

"Changed" can be better or worse than before. When the straight tail is eaten, short acids with a ring are left for a while, and then the ring is opened too [@oecdlas2005]. That is a good end. But suppose that the first step is quick and the second one slow.

::: figure fig:dgr-daughter {fig=t3-08-daughter-that-stays width=1}
A parent with a half-life of 5 days turns into a daughter with one of 200 days. Computed for one mole at the start. The instrument that looks for the parent sees the falling curve only.
:::

After 30 days nearly nothing of the parent in @fig:dgr-daughter is left, and nine tenths of the molecules are still there under another name. So a designer has to follow the *slowest* step. "The molecule has a weak place" is worth something only when the pieces have one too.

## A store with a steady input {#sec:dgr-store}

Up to here we put something in once. A town washes every day. What happens then?

Think of a tub with a hole. Each day the same amount runs in. The more is in the tub, the more runs out. At last as much runs out as in, and the level stands. Chapter 1 did this sum in steps of a year, in @eq:www-store, and E2 said in words what follows for a substance that stays (@sec:pop-goes-on). With a half-life it becomes one short formula.

::: theorem thm:dgr-store-at-the-end (The store in the end) {lean="none: a balance of one box; the limit is a short calculation"}
A substance goes into a place at the steady rate $a$, and in this place it has the half-life $t_{1/2}$. Then the store rises to
$$ S_\infty = \frac{a\, t_{1/2}}{\ln 2} \approx \qty{1.44}{}\, a\, t_{1/2}, $$ {#eq:dgr-store-end}
whatever was there at the start. After $n$ half-lives an empty store is full to the share $1 - (1/2)^n$.
:::

*Why it is true.* The rate constant is $k = \ln 2 / t_{1/2}$, and in each day the part $kS$ goes. The store stands still when $kS = a$. This gives $S_\infty = a/k$. Now look at the distance to the end, $D = S_\infty - S$. It changes by $-kD$ in each day, so it halves in each half-life, like any other amount that decays. The full steps are @exr:dgr-derive-the-store.

::: example ex:dgr-store (One kilogram a day)
A town lets 1 kg of a substance into a lake each day. How much is in the lake in the end?

| Half-life | Store in the end | Nine tenths of it after |
| ---: | ---: | ---: |
| 5 days | 7.2 kg | 17 days |
| 28 days | 40 kg | 93 days |
| 180 days | 260 kg | 1.6 years |
| 10 years | 5270 kg | 33 years |

*Look back.* The input is the same in all four rows. The last line has a second bad side, and it is easy to miss. For the first years its store grows like that of a substance that never goes. Whoever looks after two years sees a small number and says: "No problem." And if the town stops, one half is still there after ten more years.
:::

::: figure fig:dgr-store {fig=t3-08-dgr-store-that-grows width=1 interactive=dgr-store-that-grows}
The store for 1 kg a day over two years, for three half-lives. In the moving figure you choose the half-life, and the day when the input stops.
:::

Medicines are a case where design meets a limit. A medicine must last in the body for some hours, or it does no work (@sec:pil-share). A part of it leaves the body unchanged and reaches the river. A river gets it every day, so @eq:dgr-store-end holds for it. Whether a molecule can do both, last for hours and be gone in days, is an open and good question, and it is asked only at the design.

::: check chk:dgr-which-jar
Compare the balance of carbon for three substances after 28 days in @fig:dgr-which-jar.

1. In which jar is the water cleanest?
2. In which jar has the most been taken apart to the end?
3. A leaflet for substance B says "97 percent removed from the water". Is this true? What does it hide?
:::

::: figure fig:dgr-which-jar {fig=t3-08-check-which-jar width=1}
Where 100 carbon atoms of three invented substances are after 28 days.
:::
