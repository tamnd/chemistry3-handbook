---
title: How Many Grains?
---

Suppose the plan is perfect. Each kernel of the ship has the same chance. What is left is luck, and luck can be computed.

## The kernel that is not there {#sec:qst-rare}

Go back to the prediction. One kernel in 10,000 is bad, and you take 1000. The chance that the first one is good is 0.9999. The second one is good as often, and it does not know about the first. So the chance $P_0$ to find no bad one in the whole thousand is

$$ P_0 = \qty{0.9999}{}^{1000} = \qty{0.905}{}. $$ {#eq:qst-none}

Nine times in ten you find nothing. You looked at each kernel, you made no mistake, and your report says "no bad kernel found", which is true. And there are eight million of them in the ship. If you had predicted "almost never", you were thinking of the eight million. The number of bad ones in the ship does not matter. What counts is how many you expect in your bag, and that is $1000/10{,}000 = 0.1$.

How many kernels would you need to find at least one in 95 of 100 cases? Now the chance to find none may be 0.05, so $0.9999^N = 0.05$, and

$$ N = \frac{\ln \qty{0.05}{}}{\ln \qty{0.9999}{}} = \qty{29956}{}. $$ {#eq:qst-ninety-five}

About 30,000, which is three times the 10,000. This holds for each rare thing: to be 95 percent sure that you meet it, take three times as many as the number in which you expect one. (@exr:qst-three-times shows where the three comes from.) With 0.3 g for a kernel [@cheng2021], 30,000 kernels weigh 9 kg. The bag of 5 kg is too small to say "there is none".

## The scatter of a count {#sec:qst-count}

Most questions are not about "none" but about "how much". So take a mixture in which one bean in five is dark, draw 20 beans, and count the dark ones. You expect 4. @fig:qst-ten-scoops has ten such draws.

::: figure fig:qst-ten-scoops {fig=a1-01-ten-scoops width=1}
Ten scoops of 20 beans from one bag, in which one bean in five is dark. Simulated, with a fixed start. The same bag gave all ten numbers.
:::

The numbers jump, although the bag never changed. In @fig:qst-scoop-again you can choose how large the scoop is and look at two hundred scoops at once.

::: figure fig:qst-scoop-again {fig=a1-01-scoop-again interactive=scoop-again width=1}
Two hundred scoops for each size of the scoop, simulated. The dashed line is the content of the bag. In print you see three sizes. In the web edition you move the size.
:::

How wide is the cloud? The answer needs only the rule of squares and a bean that counts as 0 or 1.

::: derivation der:qst-count (The scatter of a share) {lean="none: the general statement about sums of separate chances belongs to Volume F3, and this is its use for a count"}
Let $p$ be the share of dark beans in a bag with many thousand beans. Give each bean a number: a dark one counts 1, a light one counts 0. The mean of this number over the bag is $p$.

How far is a bean from the mean? A dark one is $1-p$ away, and there is a share $p$ of them. A light one is $p$ away, and there is a share $1-p$ of them. So the mean of the squared distance is

$$ p(1-p)^2 + (1-p)p^2 = p(1-p)\,\bigl[(1-p) + p\bigr] = p(1-p). $$

Now draw $N$ beans. Each draw is separate, so the squares add (@eq:sca-squares-add), and the count of dark beans has a scatter of $\sqrt{Np(1-p)}$. You expect $Np$ dark ones. Divide the scatter by this:

$$ R = \sqrt{\frac{1-p}{Np}}. $$ {#eq:qst-relative}
:::

The size of the bag is not in @eq:qst-relative. For a kitchen bag and for a ship you need the same number of kernels, as long as the sample is a small part of the whole. People find this hard to believe. A cook knows it: one spoon tells her about the salt in the small pot and in the large one, if she has stirred.

What is in the equation is $Np$, the number of dark ones that you expect. Four dark ones give a scatter of 45 percent. For a rare thing, $1-p$ is nearly 1, and $R$ is nearly $1/\sqrt{Np}$. With 100 bad kernels in the sample you know the share to 10 percent, no matter how large the sample had to be. In @fig:qst-against-count you can read the number of grains for each scatter.

::: figure fig:qst-against-count {fig=a1-01-scatter-against-count width=1}
The scatter in percent against the number of grains, for three shares. Both scales go by factors of ten, so the root becomes a straight line. The dots show where 5 percent is reached: 400 grains, 3600 grains, 39,600 grains.
:::

| Share of the rare kind | Grains for a scatter of 10 % | for 5 % | for 1 % |
| --- | --- | --- | --- |
| 1 in 2 | 100 | 400 | 10,000 |
| 1 in 10 | 900 | 3600 | 90,000 |
| 1 in 100 | 9900 | 39,600 | 990,000 |

To make the scatter half as large, you need four times as many grains. That is expensive if a grain is a kernel, and it is cheap if you own a mill.

::: example ex:qst-maize-bag (Why the maize laboratories disagree)
A review of studies on single kernels says the same from all sides: most kernels have little of the poison or none, and a few have thousands of µg/kg [@chavez2020]. For a model, a later paper gives 40,000 µg/kg as the most probable content of a bad kernel [@cheng2021]. So take a cargo right at the limit of 20 µg/kg. How many kernels in it are bad, and what does a sample of 1.13 kg do?

If each bad kernel has 40,000 µg/kg and the mean is 20, then one kernel in 2000 is bad. A sample of 1.13 kg has $1130/0.3 = 3767$ kernels, and so you expect $Np = 1.88$ bad ones. From @eq:qst-relative

$$ R = \sqrt{\frac{\qty{0.9995}{}}{\qty{1.88}{}}} = \qty{0.73}{}. $$

The scatter of the sampling is 73 percent of the result! And the chance to have no bad kernel at all in more than a kilogram of maize is $0.9995^{3767} = 0.15$. The ship is at the limit, and one time in seven the laboratory finds nothing.

Is this simple model any good? The group of @fig:qst-shares measured the scatter of the sampling and found the square 214.0 (µg/kg)² at a mean of 20 µg/kg, and that is $\sqrt{214.0}/20 = 73$ percent [@johansson2000]. The agreement is too good. Real bad kernels are not all alike, and this makes the scatter larger, while the measured mean of 18 lots does not have to follow one model. But the size is right, and it comes from nothing more than counting. The group also made an estimate in another way, from the shape of all their results: at 20 µg/kg about 6 kernels in 10,000 are bad [@johansson2000b]. Our model has 5.
:::

## The mill {#sec:qst-mill}

Now the same bag goes through a mill. Nothing was added and nothing taken away, and the poison is the same. But where there was one bad kernel, there are now many bad crumbs, and they go everywhere (@fig:qst-two-grinds).

::: figure fig:qst-two-grinds {fig=a1-01-same-gram-two-grinds width=1}
The same share of dark material in large and in small grains. The ring is a spoon of the same mass. The left spoon has one dark grain or none. The right one has nearly its fair share, wherever you put it. The places are simulated.
:::

A spoon of 50 g holds 167 whole kernels. With one bad kernel in 2000, 92 such spoons in a hundred have none, and the other ones shout: one bad kernel among 167 gives 240 µg/kg, twelve times the truth. No spoon of whole kernels *can* give the right answer of 20. A spoon of meal can, and it does so better the finer the meal is. After the mill of @fig:qst-shares, portions of 50 g still scattered by $\sqrt{56.3}/20 = 37.5$ percent [@johansson2000]. This is the scatter of about seven bad crumbs in a portion. A finer mill would make it smaller.

So the order of the work is not free. The whole bag goes through the mill first, and the spoon comes second. If you take 50 g first and grind them afterwards, you have a fine powder of the wrong kernels.

## A constant for a powder {#sec:qst-constant}

With a powder nobody counts grains. You weigh. Let one grain have the mass $m_1$. A portion of the mass $m$ has $N = m/m_1$ grains, and @eq:qst-relative becomes

$$ R^2 = \frac{(1-p)\,m_1}{p} \cdot \frac{1}{m}. $$

Everything in the first fraction belongs to the powder: how large its grains are and how rare the interesting ones are. You cannot change it with your spoon. So the product of the mass and the square of the scatter is always the same for this powder.

::: definition def:qst-sampling-constant (Sampling constant) {lean="none: a definition; the equation behind it is derived in the text"}
The **sampling constant** $K_s$ of a powder is the mass of a portion for which the sampling scatters by 1 percent. For a portion of the mass $m$ the scatter $R$, in percent, follows from
$$ m R^2 = K_s. $$ {#eq:qst-constant}
:::

In Section 7.2 of his free textbook, David Harvey uses the equation for real work with a cereal and with a drug in the feed of animals [@harveyac21]. You do not need to know the grains for this. A laboratory weighs a few portions of about the same mass and analyses each, and the scatter of the results gives $K_s$. (If the method itself scatters much, take its part out first. The next section shows how.)

::: example ex:qst-portion (How much powder?)
Portions of 0.50 g of a ground cereal scatter by 2.0 percent, and the method itself by much less. (The numbers are invented.) How large must a portion be for 0.5 percent?

First $K_s = 0.50 \text{ g} \cdot 2.0^2 = 2.0 \text{ g}$. Then $m = K_s/R^2 = 2.0 \text{ g}/0.5^2 = 8.0 \text{ g}$. For a quarter of the scatter, sixteen times the mass. Eight grams may be too much for your vessel. Then the other way is the mill.
:::

How much does the mill give? The mass of a grain goes with the third power of its width. Half the width is an eighth of the mass, and so $K_s$ falls to an eighth (@fig:qst-portion).

::: figure fig:qst-portion {fig=a1-01-portion-and-scatter width=1}
The scatter of the sampling against the portion, for one powder in two grinds. One grain in 1000 is of the rare kind, and a cubic centimetre of grain weighs 2 g. Computed with @eq:qst-constant.
:::

::: example ex:qst-grain (From a grain to the constant)
The grains of a powder are balls 0.1 mm wide, with a density of 2 g/cm³, and one in 1000 is of the rare kind. What is $K_s$?

The volume of a ball is $\pi d^3/6$. For this grain it is $5.24 \times 10^{-7}$ cm³, so a grain weighs $1.05 \times 10^{-6}$ g, and one gram has 955,000 of them. Of these, 955 are of the rare kind, and the scatter of one gram is $100/\sqrt{955} = 3.2$ percent. So $K_s = 1 \text{ g} \cdot 3.23^2 = 10.5 \text{ g}$.

Grind to 0.05 mm. A gram now has 7.6 million grains, the scatter falls to 1.14 percent, and $K_s$ to 1.3 g. The mill has done the work of eight times the mass.
:::

The people who sell reference materials know all this. @fig:qst-certificate has three of their labels. Each says how much you must take at least. If you take less, the certificate is no longer about your spoon.

::: figure fig:qst-certificate {fig=a1-01-certificate-spoon width=1}
The portions in three certificates of NIST, on one scale by factors of ten. Data: [@srm1548b], [@srm3233], [@srm84l].
:::

## The quiet mistake {#sec:qst-too-low}

One more thing about rare grains, and it is not harmless. Go back to the spoon with 50 g of whole kernels. The mean of ten thousand such spoons is right. But it is right only because a few of them are twelve times too high. The other 92 in a hundred give zero, and if you take five spoons, you will most often get five zeros (in $0.92^5 = 66$ of 100 cases). They are all too low, and they agree to the last digit. The geologists Ingamells and Switzer wrote in 1973 that deficient subsamples may give low values, "sometimes with high precision", and that high precision "may be a symptom of gross error" [@ingamells1973]. (We read the abstract only.) Gold in rock behaves like this, and so does poison in nuts.

So ten results that agree do not show that the sample was large enough. Only the count of grains, or a second set with larger portions, can show that.

::: check chk:qst-how-many
@fig:qst-check-how-many shows three spoons from three powders.

1. Which of the three scatters least, and which most? Count, do not compute.
2. One bean in ten is dark. How many beans give a scatter of 10 percent?
3. A powder has $K_s = 0.8$ g. What is the scatter of a portion of 0.2 g?
:::

::: figure fig:qst-check-how-many {fig=a1-01-check-how-many width=1}
For the check. Three spoons with the same mass.
:::
