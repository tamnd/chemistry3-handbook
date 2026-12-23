---
title: Big numbers
---

Two friends throw coins. One throws 100 and gets 53 heads. The other one throws 10,000 and gets 5036. "Mine came closer to half," says the first, "I am off by 3, and you are off by 36." "No, mine did," says the second. "You have 53 %, and I have 50.36 %."

Who is right? Decide before you read on.

Both are. They answer two different questions, and chance treats the two in opposite ways. @fig:cha-share-of-heads shows it for one row of throws.

::: figure fig:cha-share-of-heads {fig=f1-11-share-of-heads width=1 interactive=share-of-heads}
Ten thousand throws of a coin in a row, simulated with the start number 1. (a) Heads minus half of the throws. (b) The share of heads. The bands reach one $\sigma$ to each side.
:::

The *number* of heads runs away from half. After 100 throws the band is 5 wide to each side, and after 10,000 throws it is 50. The *share* of heads runs towards half, and its band shrinks. There is no contradiction. The band on the left grows like $\sqrt N$, and this is slower than $N$. Divide by $N$, and it shrinks.

## The spread as a share {#sec:cha-relative}

::: derivation der:cha-relative (The relative spread) {lean="none: one division of two results that this chapter has already"}
A count has the mean $\bar k = Np$ and the spread $\sigma = \sqrt{Np(1-p)}$. Divide:
$$ \frac{\sigma}{\bar k} = \frac{\sqrt{Np(1-p)}}{Np} = \sqrt{\frac{1-p}{Np}} = \sqrt{\frac{1-p}{\bar k}}. $$
For a rare event $1-p$ is nearly 1, and the result is as short as it can be:
$$ \frac{\sigma}{\bar k} = \frac{1}{\sqrt{\bar k}}. $$ {#eq:cha-relative}
:::

*A count of 100 is good to 10 %, a count of 10,000 to 1 %, and a count of a million to 0.1 %.* Each further digit costs a hundred times as many. This is dear if you count by hand. But chemistry has large numbers for nothing, as the table and @fig:cha-one-over-root show.

| What is counted | Mean | $\sigma$ | Share |
| :-- | --: | --: | --: |
| flashes in 7.5 s | 3.9 | 2.0 | 51 % |
| free $\ce{H+}$ in the cell | 29 | 5.3 | 19 % |
| free $\ce{H+}$ in 1 mL at pH 7 | $6.0\times10^{13}$ | $7.8\times10^{6}$ | 1 in 8 million |
| molecules in a mole | $6.0\times10^{23}$ | $7.8\times10^{11}$ | 1 in $8\times10^{11}$ |

::: figure fig:cha-one-over-root {fig=f1-11-one-over-root width=1}
The relative spread falls with the root of the count. Both axes are logarithmic, so @eq:cha-relative is a straight line that goes down one step for two steps to the right.
:::

Read the third line again. In the millilitre of the opening the ions stray by nearly eight million. That is more than all the free ions of 200,000 cells. And no instrument notices it, since it moves the pH by 0.00000006. The glass of water is not free of chance. It only has so much of everything that chance has become invisible.

In pure water the ions come in pairs, and the spread is smaller still, by $\sqrt2$. For the argument this does not matter.

## How small can a pressure be? {#sec:cha-box-of-air}

"The pressure in this room is 1 bar." Now think of a smaller and smaller room. A pressure is the push of the molecules on a wall, and it goes with their number in the volume. At 25 °C and 1 bar there are $2.43\times10^{25}$ molecules in a cubic metre. A cube with an edge of 10 nm, which is a common size for a pore, has 24 of them. @fig:cha-sixteen-boxes has sixteen such cubes.

::: figure fig:cha-sixteen-boxes {fig=f1-11-sixteen-boxes width=1}
Air at 25 °C and 1 bar, cut into 16 cubes with an edge of 10 nm. The numbers are simulated with the seed 4. In a single cube they stray by 20 %. All 16 together have 389 molecules on average and stray by 5 %.
:::

Nobody would say that all cubes have the same pressure. Yet they are pieces of one calm gas. Where does the calm begin? Use @eq:cha-relative.

| Edge of the cube | Molecules | Spread as a share |
| :-- | --: | --: |
| 10 nm | 24 | 20 % |
| 100 nm | 24,000 | 0.6 % |
| 1 µm | $2.4\times10^{7}$ | 0.02 % |
| 1 mm | $2.4\times10^{16}$ | 6 in $10^{9}$ |

A good gauge reads a pressure to perhaps 0.1 %. So from about one micrometre on, a gas has *one* pressure, and below it only a mean one. That is why the gas laws of P1 speak of a pressure without a word of chance. They are laws of big numbers.

::: example ex:cha-smallest-sample (The smallest honest sample)
You want to know the share of ¹³C in a sample to 1 %. How many atoms do you need?

You need a count of 10,000 atoms of ¹³C. Only 1.06 % of all carbon atoms are ¹³C, so you must have $10{,}000/0.0106 = 940{,}000$ atoms of carbon, and an instrument that counts them all. They weigh $2\times10^{-17}$ g.

*Look back.* A balance never meets this limit. A tenth of a milligram of carbon has $5\times10^{18}$ atoms. But who counts single ions, flashes or cells meets it every day.
:::

## Chance does not pay back {#sec:cha-memory}

The share comes back to one half. How does the coin do it?

::: pitfall pit:cha-memory (Now it must be tails)
You throw heads ten times in a row. "In the long run there are as many tails," says your neighbour, "so now some more tails must come." Many people have this feeling.

A coin has no memory and no debts. The next throw is ½, as always. What about the long run? Say that ten heads were a surprise, and that from now on all goes as expected. After 100 more throws you have about $10 + 50 = 60$ heads of 110, or 54.5 %. After 10,000 more it is 5010 of 10,010, or 50.05 %. The ten heads are still there. Nothing has paid them back. They only *drown* in the big number, as in @fig:cha-drown.

A radioactive atom that has lived for a long time is not "due" either, and neither is a molecule that has not reacted yet.
:::

::: figure fig:cha-drown {fig=f1-11-drown width=1}
Ten heads at the start, and then what is expected. (a) The surplus of heads over one half stays at 5 for ever. (b) The share goes to one half all the same.
:::

## All on one side {#sec:cha-half-empty}

Could all the air of this room go to the other half, and leave you with nothing? You know the count from @fig:why-four-particles. One molecule is on the left side with the chance ½. For $N$ of them, which do not care about each other, it is $(\tfrac12)^N$.

@fig:cha-half-empty-room has three such boxes.

::: figure fig:cha-half-empty-room {fig=f1-11-half-empty-room width=1}
Molecules in a box, simulated with the seed 6, and the chance that all of them are in the left half at one moment.
:::

With 20 molecules it is one in a million. If the arrangement changed a thousand million times in a second, you would see it a thousand times in a second. With 100 molecules it is one in $1.3\times10^{30}$, and at the same speed you would wait for $4\times10^{13}$ years. So the empty half is lost somewhere between 20 molecules and 100. A litre of air has $2.4\times10^{22}$.

Molecules do not fill the empty half *because* it is empty. No molecule knows that there is a free place. They move as they move, and nearly all the ways to be in the box are spread over both halves.

How large is $2^{N}$ for a litre? It has $7\times10^{21}$ digits. With 3000 digits on a page the number takes more than $10^{18}$ pages. Numbers like this cannot be written. But we can write their logarithm: $N \ln 2 = 1.7\times10^{22}$. If we want to count the ways of a real sample, we have to do it in logarithms.

## The logarithm of N! {#sec:cha-stirling}

@eq:cha-ways counts with factorials, and factorials grow without mercy. Ask a pocket calculator for $69!$, and it says $1.7\times10^{98}$. For $70!$ many of them show an error, because the exponent needs three digits. We want the factorial of a mole.

::: derivation der:cha-stirling ($\ln N!$ as an area)
1. A product turns into a sum:
$$ \ln N! = \ln 1 + \ln 2 + \ln 3 + \dots + \ln N. $$
2. Read each term as a strip of width 1 and height $\ln k$, as in @fig:cha-stirling. For a large $N$ the strips are nearly the area under the curve $\ln x$ from 1 to $N$.
3. The slope of $x \ln x - x$ is $\ln x + x \cdot \tfrac1x - 1 = \ln x$. So by @eq:are-ends the area is
$$ \int_1^N \ln x\,\mathrm{d}x = N \ln N - N + 1. $$
4. If $N$ is large, nobody misses the 1:
$$ \ln N! \approx N \ln N - N. $$ {#eq:cha-stirling}
:::

::: lean der:cha-stirling
**A computer checked this.** Lean checked how far the strips are from the area. For every $N$ from 1 on, $\ln N!$ is not less than $N\ln N - N + 1$, and it is more by $\ln N$ at most. From $N = 8$ on, @eq:cha-stirling is too low by at most the share $3/N$ of itself. For 1000 particles this is 0.3 %, and for a mole nobody can measure it.
:::

::: figure fig:cha-stirling {fig=f1-11-stirling width=1}
(a) The strips $\ln 2, \ln 3, \dots, \ln 12$ and the curve $\ln x$. Each strip stands to the left of its number. The small tips above the curve are what the area misses. (b) The error of @eq:cha-stirling, in percent of $\ln N!$.
:::

This is the [formula of Stirling]{.idx} in its short form. How good is it?

| $N$ | $\ln N!$ | $N\ln N - N$ | Error |
| --: | --: | --: | --: |
| 10 | 15.10 | 13.03 | 14 % |
| 100 | 363.74 | 360.52 | 0.9 % |
| 1000 | 5912.1 | 5907.8 | 0.07 % |
| $10^6$ | 12,815,518 | 12,815,511 | 0.00006 % |

The difference itself grows, from 2 to 3 to 4 to 8. Its share vanishes. It is the story of the two friends again.

::: example ex:cha-mole-of-ways (The ways of a mole)
In how many ways can one mole of places be filled, half with ⁷⁹Br and half with ⁸¹Br? Let $N$ be the number of places. Then $W = N!/[(N/2)!\,(N/2)!]$, and
$$ \ln W = N\ln N - N - 2\left(\frac N2 \ln\frac N2 - \frac N2\right) = N \ln N - N\ln\frac N2 = N \ln 2. $$
This means something to a chemist. By @eq:why-boltzmann the entropy of these ways is $k_\mathrm{B}\ln W = N k_\mathrm{B}\ln 2$. For one mole it is $R \ln 2 = \qty{5.76}{J/(mol.K)}$.

*Look back.* $N\ln2$ is the logarithm of $2^N$, and this is the number of *all* ways, with each possible split. Does the even split have them all? No. For 100 places it has 8 % of them. But $\ln 0.08$ is $-2.5$, and beside $\ln 2^{100} = 69.3$ this is little. For a mole it is nothing that you could measure.
:::

Chemists who use the entropy live on this. They count the ways of the most likely split only, and it is as good as counting all of them.

::: check chk:big-numbers
1. You throw a million coins. How far from half do you expect to be, in heads and in percent?
2. A detector counts single ions. How many must it count so that chance gives an error of only 0.01 %?
3. How long is the edge of a cube of air at 1 bar and 25 °C that has 100 molecules on average? By how much does its pressure stray?
4. After 1000 throws you have 520 heads. You throw 1000 more. How many heads do you expect in all 2000? Your neighbour says 1000. What has he mixed up?
5. Compute $\ln 50!$ with the short formula. The exact value is 148.48. Is the error larger or smaller than for $N = 100$, in number and as a share?
:::

So far somebody has always told us the chance $p$: a table of isotopes, or the fair coin. Now take a crowd of molecules that share a store of energy. Nobody tells us the chance that one of them has much of it. We shall have to find it by counting.
