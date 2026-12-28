---
title: A count becomes a radiocarbon age
---

How do you get from the ticks of a counter to an age in years? In three steps: a count, a share, and an age. The third step holds a surprise. Laboratories use a half-life in it that they know to be wrong by two percent. They do it on purpose, and it does no harm.

## Where the atoms come from {#sec:old-from-the-air}

Particles from space hit the air, high up, and set neutrons free. A neutron meets a nucleus of nitrogen, and a proton is thrown out:
$$ {}^{14}_{7}\mathrm N + {}^{1}_{0}\mathrm n \to {}^{14}_{6}\mathrm C + {}^{1}_{1}\mathrm p . $$ {#eq:old-made-in-the-air}
The new carbon burns to carbon dioxide and mixes with all the other. Plants take it up, and animals eat the plants (@fig:old-from-air-to-bone).

::: figure fig:old-from-air-to-bone {fig=p10-07-from-air-to-bone width=1}
The way of carbon-14 from the air to a bone. Living things exchange their carbon with the air. When one dies, the exchange stops, and the atoms go back to nitrogen one by one.
:::

::: example ex:old-libby (What goes in must come out)
*The question.* In his lecture of 1960 Willard Libby made a sum that anybody can check. About 2 neutrons per second become carbon-14 above each square centimetre of the Earth. Below the same square centimetre, 8.5 g of carbon take part in the exchange, and most of it is dissolved in the sea [@nobellibby1960]. How many decays should a gram of living carbon show in one minute?

*The idea.* If this has gone on for much longer than a half-life, as many atoms decay as are made.

*The sum.* Two decays in each second for 8.5 g are
$$ \frac{\qty{2.0}{}\times60}{\qty{8.5}{}} = 14 \text{ decays per minute and gram.} $$

*Compare.* He had measured living things from all over the Earth and found 15.3. He himself said that the two agree within about ten percent. That is all that such a rough store of carbon can promise.

*Look back.* Nothing in this sum was fitted. The neutrons were counted high in the air, the carbon was estimated from the sea, and the ticks came from wood. *Three things that know nothing of each other gave the same number.* This told Libby that his clock had a level start.
:::

## One in a trillion {#sec:old-one-in-a-trillion}

Fourteen decays in a minute sound like a good supply. How many atoms stand behind them?

::: example ex:old-one-in-a-trillion (How rare is carbon-14?)
*The question.* One gram of living carbon shows 14 decays per minute. How many atoms of carbon-14 are in it, and which part of all atoms is that?

*Decays in a second.* $14/60 = 0.233$ in each second.

*The chance.* The half-life is 5,700 years, or $1.80\times10^{11}$ s. So $\lambda = \ln 2/(1.80\times10^{11}\ \mathrm s) = 3.85\times10^{-12}$ in each second.

*The atoms.* $N = 0.233/(3.85\times10^{-12}) = 6.1\times10^{10}$.

*All atoms.* One gram of carbon has $6.022\times10^{23}/12.01 = 5.01\times10^{22}$ atoms.

*The share.* $6.1\times10^{10}/5.01\times10^{22} = 1.2\times10^{-12}$. That is one atom in 800 thousand million.

*Look back.* Sixty thousand million atoms are waiting, and one of them decays every four seconds. *A counter of decays sees almost nothing of what is there.*
:::

::: figure fig:old-one-in-a-trillion {fig=p10-07-one-in-a-trillion width=1}
How many atoms of each isotope are in one gram of living carbon. Each step of the axis is a factor of 100,000.
:::

@fig:old-one-in-a-trillion shows why this is hard. It also shows a way out. Do not wait for the atoms to decay. *Count them.* Since the late 1970s machines can do that. They turn the carbon into a beam of ions and sort them by mass. A decay counter needs grams of material. A machine that counts atoms is content with half a milligram of carbon [@wikipediaradiocarbon2026]. So a museum now gives a thread where it once gave a sleeve. How such a machine works is a matter for Volume A5. For this chapter both ways end in the same number.

## The share that is left {#sec:old-share}

No laboratory works out how many atoms or decays the sample *had*. Too much is unknown: the share that the counter sees, the losses on the way. Instead it measures two things in the same machine on the same day, the sample and a *standard*. What is unknown is the same for both, and it cancels in the quotient. You know this trick from every calibration (@sec:cal-order).

::: figure fig:old-check-age-from-share {fig=p10-07-check-age-from-share width=1}
Four samples and the standard, counted in one invented machine. The background is already taken off.
:::

The standard is a batch of oxalic acid that a national institute once had made from a harvest of beets. All laboratories refer to it. The number that counts as 1 is fixed by agreement: it is what plant carbon of the year 1950 *would* have, if nobody had burnt coal and nobody had tested bombs [@wikipediaradiocarboncalculation2026]. So we write
$$ F = \frac{r_\text{sample}}{r_\text{standard}} , $$ {#eq:old-share}
where both are net rates, with the background taken off. A second standard, or the same one again, tells whether the machine drifted. The isotopes of the sample get a small correction as well, since plants do not take up all kinds of carbon alike. It is done for you in this chapter, and Volume E10 shows how.

## From the share to an age {#sec:old-share-to-age}

Now the law of decay does its work. If the sample began with $F = 1$ and nothing came in or went out, then $F = \mathrm e^{-t/\tau}$, and so $t = -\tau\ln F$. Which mean life belongs here?

::: definition def:old-radiocarbon-age (Radiocarbon age) {lean="none: a rule of the laboratories"}
The **radiocarbon age** of a sample with the share $F$ is
$$ t_\mathrm{BP} = -8033\,\ln F , $$ {#eq:old-radiocarbon-age}
in years with the letters BP. The number 8,033 is 5,568 divided by $\ln 2$. BP stands for *before present*, and the present is the year 1950 by agreement.
:::

::: figure fig:old-three-half-lives {fig=p10-07-three-half-lives width=1}
Three half-lives of the same nuclide and what each of them is for.
:::

Look at the three numbers in @fig:old-three-half-lives. In 1950 the best value was 5,568 ± 30 years. It was a mean of three measurements of the time [@nobellibby1960]. Later work gave 5,730, which still stands in many books [@usgsclocks2001]. The tables of today have 5,700 ± 30 [@iaealivechart2026]. By then thousands of ages had been printed with the first one. Should all of them be changed, and again with each better value?

The laboratories decided to keep the old number for ever. *They took it as a rule, and no longer as a claim about nature.* A length in feet is not false because a foot is no natural unit. And the error disappears by itself in the next step. For the curve that turns such an age into years was made with the same 8,033. *If you use the same wrong ruler twice, once for the sample and once for the scale, its fault goes out.*

So a radiocarbon age is no age in years. It is a way to write a share. That is the reason for the two letters: "2,250 BP" says $F = 0.7557$ and nothing else. Never write it as "2,250 years ago".

::: example ex:old-half-of-it (Half of it)
*The question.* A sample has exactly half of the radiocarbon of the standard. What is its radiocarbon age, and how long ago did the plant die?

*The age.* $-8033\times\ln 0.5 = 5{,}568$ BP.

*The time.* If the air had always been the same, the plant would have died 5,700 years ago, because that is how long the atoms need. The two numbers differ by 132 years.

*Look back.* Is the laboratory wrong by 132 years? It would be, if it sold "5,568 BP" as a time. It does not. And the air has *not* always been the same. For a share of one half the real curve gives about 6,350 calendar years. Neither number was the answer.
:::

## The doubt {#sec:old-doubt-of-an-age}

An age without a doubt cannot be used. Where does the doubt come from? From the count. The share is a quotient of two net rates, so its relative doubt is made of theirs, with squares added (@eq:prp-relative). How does it pass through the logarithm? A small change of $F$ by $u(F)$ changes $\ln F$ by $u(F)/F$. So
$$ u(t_\mathrm{BP}) = 8033\,\frac{u(F)}{F} . $$ {#eq:old-doubt}

*One percent of doubt in the share is 80 years, for each age.* That is the number to keep. To reach 25 years you need 0.31 percent, and that is more than 100,000 counts. Four times the counts give half the doubt.

::: figure fig:old-share-to-age {fig=p10-07-share-to-age width=1 interactive=old-share-to-age}
From the share to the age. A band of ±0.003 in the share, laid on the curve at three places. On screen a slider moves the share. A model.
:::

@fig:old-share-to-age shows the same thing for a fixed step in the share. A machine that measures $F$ to ±0.003 gives ±24 years when the sample is young. At $F = 0.10$ the same step is ±241 years. At $F = 0.01$ it is thousands of years. An old sample has few atoms left, and a small mistake is large compared with them. Near 50,000 years the method ends. There, less than three thousandths are left, and each blank test of the machine shows about as much.

::: check chk:age-from-share
1. Read the four rates in @fig:old-check-age-from-share. Compute $F$ and the radiocarbon age of each sample.
2. A laboratory reports $F = 0.7000 \pm 0.0035$. What are the age and its doubt?
3. A student uses 5,700 years in place of 5,568 and is proud of it. How much older do his ages come out, in percent? Why will his result not fit the curve of the next section?
4. A leaf of today has $F$ a little above 1. What would @eq:old-radiocarbon-age give, and what do you conclude about the "start" of this leaf?
:::
