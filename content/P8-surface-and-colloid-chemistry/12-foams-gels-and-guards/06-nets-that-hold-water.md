---
title: Nets That Hold Water
---

Until now each guard has kept two things apart. Now we let them hold hands. A jelly with 97 g of water and 3 g of gelatine stands on a plate and shakes. *How can three grams stop ninety-seven?*

## From wall to wall {#sec:fom-net}

They do not stop the water. In a jelly each molecule of water runs about nearly as it does in a glass, and sugar and colour wander through. What cannot move is the net. For the glass to flow, all the water would have to flow past the threads, and the holes are narrow.

::: figure fig:fom-net {fig=p8-12-net-through-the-glass width=1}
Three glasses with the same threads in water. Left, they are loose, and it is a liquid. Middle, there are pieces of net, and it is a thick liquid. Right, one net goes from wall to wall, and the glass stands.
:::

What counts is one thing: is there a net that goes from wall to wall (@fig:fom-net)? You know this moment as the gel point (@def:gel-gel-point). One piece of net less, and the glass runs.

And why does the water not drip out below? A net can only lose water if air comes in for it. At the outside air has to press into a hole of some nanometres. For a radius of 5 nm @eq:crv-laplace asks for $2\times0.072/(5\times10^{-9}) = \qty{29}{MPa}$. The weight of 10 cm of water is 0.001 MPa. *The water stays for the same reason as in a sponge, only that here the holes are ten thousand times finer.*

## Little is enough {#sec:fom-little-is-enough}

How stiff is it? Mojgan Zandi measured jellies of gelatine at 20 °C for a dissertation in Duisburg [@zandi2008]. We have read the values at the end of the curves from his drawing (@fig:fom-little-is-enough).

::: figure fig:fom-little-is-enough {fig=p8-12-little-is-enough width=1}
Stiffness of three jellies of gelatine at 20 °C, read by us from a figure in [@zandi2008]. Both scales go in steps of ten. The dashed line shows what "twice as much, twice as stiff" would look like.
:::

| Gelatine, % | Stiffness $G$, Pa | Strands that carry, in 1 m³ | Strands for each chain | Width of a hole, nm |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 2.5 | $6\times10^{20}$ | 0.01 | 117 |
| 3 | 210 | $5\times10^{22}$ | 0.3 | 27 |
| 5 | 830 | $2\times10^{23}$ | 0.7 | 17 |

Table: The three jellies. The last three columns are our estimate, with $G = n\,k_\mathrm{B}T$ and with chains of 110 kg/mol.

From 1 to 3 percent the stiffness grows by a factor of 84, and that is the fourth power of the share. From 3 to 5 percent it is still nearly the third power. *Why so steep?* A strand of net that is pulled long pushes back with about $k_\mathrm{B}T$, because a stretched chain has fewer ways to lie. So $G/k_\mathrm{B}T$ counts the strands that carry. At 1 percent there is one for each hundred chains. All the others hang loose, or are knotted into pieces that end somewhere. At 5 percent most of the chains carry. *You do not only add threads. You also give work to those that were idle.*

Do not take the numbers for more than they are. Another group gives between 1 and 10 kPa for a jelly with 5 percent [@baumberger2006], and that is more than Zandi's 0.8 kPa. The gelatine was another one, and it had more time or a colder place. A jelly goes on getting stiffer for days, because more and more knots form. In @lab:fom-how-little-holds-water you look for the border with four cups.

## Grains in a chain {#sec:fom-grains-in-a-chain}

A net need not be of threads. Take the clay of Chapter 11 and give it much salt. The grains stick at every touch, and the lumps become loose, with long arms (@sec:dlv-loose-and-dense). If there are few grains, the lumps sink. If there are enough, the lumps grow until each touches its neighbours, *before* they have time to sink. Then nothing sinks any more, because each lump stands on the next.

::: definition def:fom-colloidal-gel (Colloidal gel) {lean="none: a definition"}
A **colloidal gel** is a net of grains that stick to each other, which goes through the whole vessel and holds the liquid in it.
:::

::: figure fig:fom-chain-net {fig=p8-12-grains-in-a-chain width=1}
Grains that stick, with and without a way from wall to wall. Left, few grains: the lumps sink. Right, more grains: the lumps touch, and the net stands. Simulated in a flat world with a fixed seed.
:::

::: example ex:fom-thin-net (How few grains can hold a glass?)
*Question.* Build the thinnest net that you can think of: straight chains of balls, one ball thick, along the edges of cubes with the side $L$. Which share of the volume is grain?

*Work.* To each cube belong three edges. An edge has $L/2a$ balls of the radius $a$. So
$$ \varphi = \frac{3\,\dfrac{L}{2a}\cdot\dfrac{4}{3}\pi a^3}{L^3} = 2\pi\left(\frac{a}{L}\right)^2 . $$ {#eq:fom-thin-net}
For $a = \qty{0.1}{µm}$ and $L = \qty{10}{µm}$ this is 0.0006, less than a tenth of a percent. For balls ten times as large it is 6 percent.

*Check.* If the balls touch everywhere, $L = 2a$, the formula gives $\pi/2$, more than the whole volume. There the corners are counted three times, so it is good only for $L \gg a$.

*What it means.* Real nets need more, because no chain is straight, and one ball that lets go would cut it. But the direction is right: *the smaller the grain, the less of it you need.*
:::

Yoghurt is such a gel. Its grains are the balls of casein in milk. The acid of the bacteria takes the charge from their hair, the hair falls down, and the balls stick (@sec:ami-milk). Between two and three grams of casein hold 100 g [@wikipediamilk2026]. You do not even need a spoon to see the difference to a jelly of gelatine. Take a spoonful out and wait. In the hole there gathers a clear liquid. The net of grains goes on pulling itself together, and it presses water out.

| | Net of threads | Net of grains |
| :-- | :---------- | :---------- |
| Example | gelatine | yoghurt, clay, thick paint |
| What holds | knots of wound chains | the pull between grains that touch |
| Opened by | warmth | a push, and it closes again |
| Left standing | gets stiffer | gets stiffer and may lose water |

Table: Two kinds of net.

Look at the third line once more. It is the subject of the next section.

::: check chk:fom-net (Check yourself)
1. At 1 percent the jelly has 2.5 Pa. What do you expect for 2 percent, if the fourth power holds?
2. Why can sugar wander out of a jelly, and the gelatine cannot?
3. In @eq:fom-thin-net the balls become half as large, and the cubes stay. What happens to the share of grain?
4. A clay with 1 percent of grains sinks in salt water, and one with 10 percent does not. What is the difference?
:::
