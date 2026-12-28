---
title: Two Clocks in One Grain
---

## A seat for uranium {#sec:wcl-seat}

Now to the grain of the first page. It is zircon, $\ce{ZrSiO4}$, and in it each zirconium ion sits between eight oxide ions. Such a seat has a size and a charge.

::: figure fig:wcl-seat {fig=e4-07-uranium-has-a-seat width=1}
One seat in zircon and three ions that might take it, all drawn to one scale. Radii for eight neighbours from [@shannon1976].
:::

Zirconium has the charge 4+ and a radius of 84 pm. Uranium, $\ce{U^4+}$, has the same charge and 100 pm. It is a little large, but it gets in. Lead comes as $\ce{Pb^2+}$, with 129 pm and only half the charge. It stays outside.

So a zircon has uranium in it, from ten parts in a million up to one part in a hundred by mass [@wikipediazircon2026]. And it has almost no lead of its own. This is the kind case from Volume P10 (@sec:old-guest-list): the lower half of the glass was empty. One can even test it. Ordinary lead always brings some lead-204 along, and no decay makes lead-204. Where there is none, there was no ordinary lead either.

::: definition def:wcl-uranium-lead-dating (Uranium-lead dating) {lean="none: a definition, with nothing to prove"}
**Uranium-lead dating** finds the age of a mineral from two clocks at once, uranium-238 with lead-206 and uranium-235 with lead-207. The two ages are compared.
:::

## Two mothers, two ages {#sec:wcl-two-mothers}

Between uranium and lead lies a long chain of short-lived nuclides (@def:clk-decay-chain). After some millions of years they no longer matter, and each clock follows its slow first step:
$$ \frac{{}^{206}\mathrm{Pb}}{{}^{238}\mathrm{U}} = e^{\lambda_{238} t} - 1, \qquad \frac{{}^{207}\mathrm{Pb}}{{}^{235}\mathrm{U}} = e^{\lambda_{235} t} - 1. $$ {#eq:wcl-two-clocks}

This is @eq:wcl-line without its first term. The two half-lives are 4468 and 704 million years, so one clock runs more than six times as fast as the other.

::: example ex:wcl-two-clocks (One grain, two ages)
A grain grew 2.50 Ga ago and stayed closed. Which ratios does it have, and what do they say if it has lost 30 percent of its lead a short time ago?

*Closed.* $\lambda_{238} = \ln 2/4.468 = 0.1551$ and $\lambda_{235} = \ln 2/0.704 = 0.9846$, both for a thousand million years. The ratios are $e^{0.1551 \times 2.50} - 1 = 0.474$ and $e^{0.9846 \times 2.50} - 1 = 10.7$. Both ages are 2.50 Ga.

*After the loss.* Lead-206 and lead-207 are the same element, and they go in the same share. The ratios are $0.7 \times 0.474 = 0.332$ and $0.7 \times 10.72 = 7.51$. The first clock says $\ln(1.332)/0.1551 = 1.85$ Ga. The second says $\ln(8.51)/0.9846 = 2.17$ Ga.

*Look back.* The clocks disagree by more than 300 million years. Both are too young, and the slow one is further off.
:::

::: figure fig:wcl-two-clocks {fig=e4-07-two-clocks-agree width=1 interactive=two-clocks-agree}
The ages that both clocks show, against the true age of the grain. Closed: both lie on the diagonal. After a loss of 30 percent of the lead today: both lie below, and they part. On screen one slider moves the true age and another the loss. A model.
:::

## When they agree, and when they do not {#sec:wcl-disagree}

Why does the slow clock suffer more? The ratio of the slow clock climbs almost evenly. Take away 30 percent of it, and you go back by nearly 30 percent of the time. The ratio of the fast clock climbs steeply near the end, because its mother is nearly used up and stands below the line. There a short way back in time is enough to make the ratio smaller by 30 percent.

::: figure fig:wcl-lead-that-left {fig=e4-07-lead-that-left width=1}
What the two clocks of a grain of 2.50 Ga show when 0, 10 or 30 percent of its lead left it a moment ago. Computed from @eq:wcl-two-clocks.
:::

This is the use of two clocks in one grain. *When they agree, there is hardly a way in which both could be wrong by the same amount.* A half-life was measured for each of them, and one is not made from the other. When they disagree, the grain tells you two things: something happened to it, and it is older than both ages say.

How to get the true age back in spite of a loss you have seen in Volume P10 (@sec:old-line-of-agreement). Volume E10 goes on with it. Here one rule is enough: *trust no grain whose two clocks disagree.*

## A grain has rings {#sec:wcl-rings}

One zircon is not always one crystal. A grain can come into a new melt and go on growing there. Then it has an old core and a young rim, like a tree with two summers. Heat a whole grain and measure it at once, and you get a mean that is the age of nothing.

::: figure fig:wcl-rings {fig=e4-07-zircon-with-rings width=1}
A cut and polished zircon. A narrow beam takes ions from one small place, so that core and rim get their own ages. Drawn after a grain with a core of 4374 Ma and a rim of about 3400 Ma [@kusiak2023].
:::

So laboratories cut the grain, polish it, and look for the rings. Then a narrow beam of ions knocks atoms out of one small spot, and a mass spectrometer counts them. In this way one grain of the Jack Hills gave a core of 4374 Ma and a rim of about 3400 Ma [@kusiak2023]. Two events are written in one grain of sand.

Even the rule of the two clocks has a hole. Lead can move inside a grain without leaving it. One spot in a grain of the Jack Hills once gave 4463 Ma, and the two clocks agreed. It would have been the oldest grain of all. A second look showed that lead had gathered under the beam, and the grain is about 4300 Ma old [@kusiak2023]. So careful people measure many spots in a grain, and many grains, before they speak of a record.

::: figure fig:wcl-check-agree {fig=e4-07-check-do-they-agree width=1}
For the check below. Three grains with their two ratios.
:::

::: check chk:wcl-do-they-agree
1. Compute both ages for each grain in @fig:wcl-check-agree. Which grain stayed closed, and which one lost lead?
2. One of the two closed grains comes from a stone that somebody calls "1.5 Ga old". Which one is it?
3. For the grain that lost lead: is it older or younger than its two ages?
:::
