---
title: Doors of protein
---

A sheet of pure lipids would starve a cell. Glucose needs 13 days, and the cell needs it now. The way out is a door, and doors are made of protein. In many membranes proteins take up about half of the area [@bionumberslipids2026]. Between a fifth and a third of all the kinds of protein of a living thing belong to a membrane [@wikipediatransmembrane2026].

## Twenty oily residues {#sec:lip-crossing}

What must a chain have to cross the oil? Its side chains can be oily, that is easy. But each residue also has a C=O and an N-H in its backbone, and these are held by water. In oil there is no water. An α helix solves it. In a helix each of these groups has its partner in the same chain (Chapter 4). So a helix with oily side chains can stand in the oil, and nothing is left open.

How long must it be? One residue makes a helix 0.15 nm longer. The oily part of the sheet is 3 nm thick. So

$$ \frac{\qty{3.0}{nm}}{\qty{0.15}{nm}} = 20 \text{ residues.} $$

Look for this number in a sequence. A row of about twenty oily residues is a good sign of a piece that crosses a membrane [@wikipediahydrophilicity2026]. You can find it with a pencil, and without any structure (@fig:lip-helix).

::: figure fig:lip-helix {fig=b1-11-helix-that-crosses width=1}
One helix across a sheet, and its sequence below as a row of badges: twenty oily residues in the middle, and residues for water at both ends. A drawing to scale in its height. The sequence is invented for this page.
:::

One helix can hold a protein in the sheet, like a pin. It makes no door. A door needs several of them in a ring, with oily sides to the tails and other side chains to the middle. The other way to build a door is a barrel made of β strands. This is how doors in the outer sheet of many bacteria are built [@wikipediatransmembrane2026].

And the proteins move. They sit in a liquid and wander sideways as the lipids do. In 1972 S. J. Singer and Garth Nicolson made a picture of this, a sea of lipids with proteins floating in it. They called it the *fluid mosaic* [@wikipediafluidmosaic2026].

## Downhill and uphill {#sec:lip-doors}

There are three kinds of doors, and you can tell them apart by counting.

::: figure fig:lip-doors {fig=b1-11-channel-and-pump width=1}
A channel, a carrier and a pump in one sheet. The first two let a substance go downhill, from much to little. The pump moves it uphill and pays with ATP. Below the first two stands how many pass in one second.
:::

**A channel** is a hole with a filter. While it is open, a million ions or more go through in a second [@wikipediaionchannel2026]. The filter is made of groups that stand where the water of the ion was. So the ion gives up its water and does not pay the full price. A channel for water lets about $10^9$ molecules pass in a second, one behind the other. No ion comes with them, and not even H⁺ [@wikipediaaquaporin2026].

**A carrier** is never open to both sides. It takes a molecule on one side, changes its shape and gives it away on the other side. This takes time. A carrier for glucose moves about 100 molecules in a second [@bionumberstransporters2026].

**A pump** does the same, and it goes uphill. It needs something that pays. The best known one takes three Na⁺ out of an animal cell and brings two K⁺ in for each ATP [@wikipedianakpump2026]. It is the reason why there is much K⁺ inside your cells and much Na⁺ outside. How much energy such a gradient holds is told in B2.

A channel and a carrier change nothing about the end. They only bring it sooner, as an enzyme does. Only a pump can bring a cell to a place where it would not go by itself.

::: example ex:lip-carriers (A thousand doors)
**How long does our ball of 1 µm radius need for its glucose when it has 1000 carriers?** *Outside there are 5 mmol/L of glucose. Each carrier brings in 100 molecules in a second. For this sum we let them work at full speed all the time.*

*How many are needed?* The ball has $\tfrac{4}{3}\pi \times 1^3 = 4.19$ µm³ $= 4.19 \times 10^{-15}$ L. With 5 mmol/L this is $4.19 \times 10^{-15} \times 0.005 \times 6.022 \times 10^{23} = 1.3 \times 10^7$ molecules.

*How long?* 1000 carriers bring $10^5$ in a second. So it takes 126 s, two minutes, and without them 13 days.

*How much room do they need?* A door has an area of about 10 to 20 nm² [@bionumberstransporters2026]. A thousand of them take 0.02 µm², and the ball has 12.6 µm². That is less than two parts in a thousand.
:::

## The voltage of a cell {#sec:lip-voltage}

Now put one kind of channel into the sheet and see what comes out of it. Inside there is much K⁺, and outside there is little. The channel lets only K⁺ pass.

K⁺ goes out, because there is more of it inside. But each ion that goes takes a plus with it and leaves a minus behind. The inside becomes negative against the outside, and this pulls K⁺ back. The more ions have gone, the stronger is the pull. At some point as many go in as go out (@fig:lip-voltage).

::: figure fig:lip-voltage {fig=b1-11-voltage-from-a-leak width=1}
A sheet with channels for K⁺ only. First: more K⁺ inside, and no voltage. Then: a few ions have gone out, and they stay close to the sheet, across from the minus that they left. Last: as many go in as go out. The number of ions is not to scale.
:::

The voltage at which this happens is the one of a cell with two concentrations, and you know the equation from @sec:ele-nernst:

$$ E = \frac{RT}{zF} \ln \frac{c_\text{outside}}{c_\text{inside}} . $$ {#eq:lip-nernst}

$E$ is the voltage of the inside against the outside, and $z$ is the charge of the ion with its sign. At 37 °C a factor of ten between the concentrations is worth 62 mV.

::: example ex:lip-voltage (Potassium of a cell)
**What voltage do 100 mmol/L of K⁺ inside and 4 mmol/L outside make at 37 °C, when only K⁺ can pass?** *The concentrations are typical of a mammal's cell and of blood [@bionumbersions2026].*

$$ E = \frac{\qty{8.314}{} \times \qty{310.15}{}}{1 \times 96485} \times \ln \frac{4}{100} = \qty{0.02673}{} \times (-\qty{3.22}{}) = \qty{-0.086}{V} . $$

That is −86 mV. The sign is right: K⁺ has left, and the inside is negative.

*Compare with nature.* A muscle cell at rest has about −90 mV and a nerve cell −40 to −80 mV [@milo2015d]. One ion and one kind of door explain most of it. The rest comes from a few Na⁺ that leak in. They pull the voltage up.
:::

A tenth of a volt sounds small. But the sheet is thin. Divide 0.086 V by 4 nm, and you get 21 million volts for each metre. The charges of a protein in the sheet feel this field, and some channels open or close with it. A nerve works in this way, and that is a story for Physics 3.0.

So how many ions had to go? A tiny part of them. A problem of this chapter counts them, and it finds that the concentration inside hardly changes.
