---
title: Up, down, and pushed down
---

Sixty packets are in the gas, and sixty molecules are upstairs. What do they do now? They cannot stay there for ever, or the gas would be full after a while, and the gap in the light would close.

They come down. Many of them give their energy to a neighbour in a collision, and then the gas is a little warmer. Others give it back as light. And for this there are two ways, one of them so strange that nobody had looked for it until Einstein needed it for a sum in 1916 [@wikipediaeinsteincoefficients2026].

## Three things between two levels {#sec:wlt-three-things}

::: figure fig:wlt-three-ways {fig=p5-01-three-ways width=1}
Everything that light and two levels can do with each other. Left: a packet comes, and the molecule goes up. Middle: the molecule falls by itself and gives a packet. Right: a packet comes, the molecule falls, and two packets go on.
:::

The first way you know. It is absorption.

::: definition def:wlt-spontaneous-emission (Spontaneous emission) {lean="none: a definition"}
A molecule in an upper state can fall to a lower one with no light around it, and it gives a photon. This is **spontaneous emission**, light that comes by itself. The number $A_{ul}$ says how often it happens: it is the part of the lifted molecules that falls in this way in each second.
:::

The two letters below $A$ stand for the upper and the lower state, in this order. Nobody can say *when* one molecule falls, only how likely it is in the next second, as with an atom that decays. The photon may leave in any direction.

::: definition def:wlt-stimulated-emission (Stimulated emission) {lean="none: a definition"}
A photon that fits can also make a molecule in the *upper* state fall. The molecule gives a second photon, and the first one flies on. This is **stimulated emission**, light that light has called. The new photon has the same energy as the one that called it, and it goes in the same direction [@wikipediastimulatedemission2026].
:::

Called light is the exact opposite of absorption. In one case a packet is missing in the beam, in the other case there is one packet more. No machine behind the tube can tell who was the first photon and who is the second (@fig:wlt-called-light-goes-along).

::: figure fig:wlt-called-light-goes-along {fig=p5-01-called-light-goes-along width=1}
Six lifted molecules, twice. Above, they fall by themselves, and the photons go anywhere. Below, light from the left calls them, and the new photons go along with it.
:::

## The crowd below decides {#sec:wlt-the-crowd-below}

Light does not ask a molecule on which step it stands. If the packet fits, it pushes the lower ones up and the upper ones down, and for two single states it does both equally well. (The next part shows that nothing else is possible.) So the beam loses a packet for each molecule that goes up, and it gets one back for each molecule that is called down.

::: figure fig:wlt-why-the-crowd-below-decides {fig=p5-01-why-the-crowd-below-decides width=1}
Ten molecules below, two above, and light that gives each of them the same chance. Five go up and one comes down. The beam has lost four packets. With as many above as below it would lose none.
:::

What you see as a gap is therefore a difference:

$$ \text{packets lost} \;\propto\; N_\mathrm{lower} - N_\mathrm{upper}. $$ {#eq:wlt-net}

Put the numbers of the last sections into it.

- For the shaking of CO at 298 K, the upper state is empty. All that light does is lift.
- For the first step of turning, the upper state is 98 percent as full as the lower one. Of each 100 packets that are taken, 98 are given back, and the line is made by the small rest. This line gets stronger when the gas is *colder*.
- With more molecules above than below, the difference changes its sign. The beam gets *stronger* on its way.

Heat alone can never do the last thing, because the factor of Boltzmann is always smaller than one. You need a trick. In 1953 three people at Columbia University in New York, Charles Townes, James Gordon and Herbert Zeiger, had one [@wikipediamaser2026]. They took ammonia. Its lowest level is split into a pair, 0.80 cm⁻¹ apart, because the nitrogen can be on two sides of the three hydrogens (@sec:box-two-wells). In a bottle at 298 K, of 1000 molecules in this pair 501 are in the lower state and 499 in the upper one. That is nearly even, and still the wrong way round. So they sent a beam of the molecules through an electric field that let only the upper ones through to a metal box. There a little light of 24.0 GHz called the first molecules down, their light called more, and the box began to sing. The paper of 1954 bears the title "Molecular Microwave Oscillator and New Hyperfine Structure in the Microwave Spectrum of NH₃" [@gordon1954]. The machine got the name **maser**, for microwaves that are made stronger by called light. With visible light the same idea is the laser.

## What the two ways down have to do with each other {#sec:wlt-balance}

How often does a lifted molecule wait for a call, and how often does it fall by itself? You do not need to know anything about the molecule for this. You need only a closed box that has the same temperature everywhere.

::: derivation der:wlt-einstein (Called light against free light) {lean="none: an argument about rates, from the factor of Boltzmann"}
Take molecules with two single states in a closed box. The walls, the gas and the light in the box have the temperature $T$. Wait until nothing changes any more.

*The three streams.* In each second a molecule below goes up with a chance that grows in step with the light, so write it as $B\rho$. Here $\rho$ says how much fitting light is in the box, and $B$ belongs to the molecule. A molecule above is called down with the chance $B'\rho$, and it falls by itself with the chance $A$.

*The balance.* As many go up as come down (@fig:wlt-balance-of-einstein):
$$ N_l\,B\rho = N_u\,(A + B'\rho). $$ {#eq:wlt-balance}

*First use: a very hot box.* When $T$ grows without end, the light grows without end too, and $A$ can be forgotten beside $B'\rho$. At the same time $N_u/N_l$ goes to one. So $B = B'$. But $B$ and $B'$ belong to the molecule and know nothing of the temperature. If they are equal in the hot box, they are equal always. Light calls down as well as it lifts.

*Second use: any box.* Now $N_u/N_l = \mathrm{e}^{-x}$ with $x = h\nu/kT$. Divide the balance by $N_u$:
$$ \mathrm{e}^{x} B\rho = A + B\rho, \quad\text{so}\quad \frac{B\rho}{A} = \frac{1}{\mathrm{e}^{x} - 1}. $$ {#eq:wlt-called-over-free}
On the left stands the number of molecules that light calls down for each one that falls by itself. On the right stands nothing but the packet and the temperature.
:::

::: figure fig:wlt-balance-of-einstein {fig=p5-01-balance-of-einstein width=1}
The three streams between two levels in a box at one temperature. The width of each arrow is its stream. Drawn for $x = \ln 2$: then one molecule is called for each one that falls by itself.
:::

The result does not care which molecule it is. It could be a gas, a dye or a metal in a lamp. That is why it was worth the trouble.

::: example ex:wlt-by-itself-or-called (By itself or called?)
Lifted molecules sit in a dark room at 298 K. "Dark" means that only the heat of the walls sends light. How do they come down with light, (a) from the first turning step of CO, 3.845 cm⁻¹, (b) from the bend of CO₂, 667 cm⁻¹?

*(a)* $x = 3.845/207.1 = 0.01856$, and $1/(\mathrm{e}^{0.01856} - 1) = 53$. For each molecule that falls by itself, light calls down 53. A dark room is a bright place for microwaves.

*(b)* $x = 3.220$, and $1/(\mathrm{e}^{3.220} - 1) = 0.042$. Of 25 molecules one is called, and the others fall by themselves.

A second look: for a small $x$ the result must be near $1/x$, less one half. $1/0.01856 = 53.9$, and less one half this is 53.4. For a large $x$ it must be near $\mathrm{e}^{-x} = 0.040$, and it is.
:::

::: figure fig:wlt-called-over-free {fig=p5-01-called-over-free width=1}
Called light for each photon of free light in a room of 298 K, computed from @eq:wlt-called-over-free. The two dots are the two lines of the example. Both ways are equally frequent at 144 cm⁻¹.
:::

At 144 cm⁻¹, which is $\ln 2$ times 207, both ways are equally frequent. Below it, in the land of turning, called light rules. Above it, in the land of shaking and of electrons, molecules in the light of a room fall by themselves. How long they wait before they fall, Chapter 2 tells you.

## Ten times as much light {#sec:wlt-more-light}

Back to the forecast from the opening page. The gas takes 60 of each 100 photons at 2172.76 cm⁻¹. Then the lamp gets ten times as bright, and then the light changes to 2174.5 cm⁻¹.

*The brighter lamp.* Ten times as many photons come, and the gas takes ten times as many of them. Each photon meets the same crowd of molecules in the lower state, and it has the same chance to get through as before. So the share stays: 60 of each 100. On a curve that shows the share, nothing at all happens.

*The other colour.* 2174.5 lies between two teeth of the comb. The next tooth on each side is more than 1.7 away, and a tooth is only about 0.005 wide. No pair of states of the molecule has this distance. The gas takes about 0 of 100, and the lamp may be as bright as it likes. **Answer B is right.**

If you had A, you may have thought that the gas has only a fixed number of places and is soon full. If you had C or D, you may have thought that more light pushes harder. But photons come one at a time, and each molecule sees one packet, not the whole beam. **The colour decides whether light is taken. The brightness decides how often.** A weak lamp of the right kind wins against a strong one of the wrong kind, and you have met this before with metals and electrons (@sec:lin-weak-lamp-wins).

::: figure fig:wlt-check-more-light {fig=p5-01-check-more-light width=1}
For question 3. The same gas, and two lamps. Which pair of curves belongs together?
:::

Is there no limit? There is one, and @eq:wlt-net has it. If the light is so strong that it lifts the molecules faster than they come down, the upper state fills. The difference gets smaller, and the gas takes a smaller share. A lamp hardly ever does this. A laser can, and A9 uses it. The gas gets *clearer* in strong light, not darker, and the light of the wrong colour still passes.

::: check chk:up-down-and-pushed-down
1. In @fig:wlt-why-the-crowd-below-decides, how many packets would the beam lose or win with six molecules below and six above? And with two below and ten above?
2. Why can heat alone never make a maser?
3. @fig:wlt-check-more-light has two pictures: the light behind the tube, and the share that passes. What does a lamp of twice the brightness change in each one?
4. An astronomer finds a cloud of gas at 10 K. Do lifted CO molecules in it fall by themselves or because light calls them, if only the light of 10 K is there? Use $kT/hc = 6.95$ cm⁻¹ and the line at 3.845 cm⁻¹.
:::
