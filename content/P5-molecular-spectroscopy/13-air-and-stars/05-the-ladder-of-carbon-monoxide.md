---
title: The Ladder of Carbon Monoxide
---

## Turn round and look up {#sec:sky-look-up}

Now the satellite may go on without us. Turn round. Between the stars there are clouds of gas, colder than anything on Earth and so thin that a good vacuum in a laboratory is a crowd beside them. Out of such clouds stars are made. How cold are they, and which way do they move?

Nearly all of this gas is hydrogen, $\ce{H2}$. And hydrogen says nothing. It has two equal ends, so it has no dipole, and in the cold it has no other way to give light. You know this from the nitrogen of the air: whoever does not take part is dark.

But there is a talker in the crowd. The second most common molecule in such a cloud, far behind hydrogen, is carbon monoxide, $\ce{CO}$ [@wikipediamolecularcloud2026]. (On Earth it is a poison. Nobody can see or smell it, and it kills. A detector belongs in each home that burns something, for heat or for cooking [@epaco2026]. Here it is only a line on paper.) Its two ends are not equal. It has a small dipole, and when it falls by itself to a slower turn, it sends a packet of radio light. In the clouds the hydrogen bumps into it and keeps it turning (@fig:sky-cloud). So astronomers follow the lines of carbon monoxide when they want to see the hydrogen.

::: figure fig:sky-cloud {fig=p5-13-cloud-of-hydrogen-shown-by-co width=1}
A piece of a cold cloud, much too crowded in the drawing. The pairs of white balls are hydrogen: they turn, but no light comes from them. The one molecule with two different ends speaks for all.
:::

## Lines that call their temperature {#sec:sky-lines-call}

The levels of a turning stick stand at $hc\tilde BJ(J+1)$, and each has $2J+1$ states (Chapter 3). For carbon monoxide the steps are tiny. If you divide them by $k$, you get a temperature, and that is a good way to see what a cold cloud can do. The level $J$ = 1 lies 5.5 K above the floor, $J$ = 2 lies 16.6, $J$ = 3 lies 33.2, and $J$ = 6 lies 116 K.

::: example ex:sky-cold-cloud (Two floors in a cold cloud)
How many molecules sit in $J$ = 1 for each one in $J$ = 0, at 10 K and at 20 K?

*The sum.* The level has three states and stands 5.53 K high. So
$$ \frac{N_1}{N_0} = 3\,\mathrm{e}^{-\qty{5.53}{}/10} = \qty{1.7}{} \quad\text{and}\quad 3\,\mathrm{e}^{-\qty{5.53}{}/20} = \qty{2.3}{} . $$

*What this means:* even at 10 degrees above the lowest temperature that there is, more molecules turn than rest. Only the three states of the upper floor make this possible.
:::

The first line changes little between 10 and 20 K. Go higher up the ladder, and the crowd becomes a much better thermometer (@fig:sky-four-ladders).

::: figure fig:sky-four-ladders {fig=p5-13-ladder-at-four-temperatures width=1}
One hundred molecules of carbon monoxide on their levels at 10, 20, 50 and 300 K. At 300 K more than half of them are above the picture. Calculated from the places of the lines [@jplco2026].
:::

::: example ex:sky-warm-gas-shows-high-lines (Warm gas shows high lines)
Compare the floors $J$ = 6 and $J$ = 1. They have 13 and 3 states, and they lie 110.6 K apart. For each molecule in $J$ = 1 there are
$$ \frac{13}{3}\,\mathrm{e}^{-\qty{110.6}{}/T} $$
in $J$ = 6. At 10 K this is 0.00007, at 20 K 0.02, and at 50 K 0.5.

*What this means:* between 10 and 50 K the crowd in $J$ = 1 falls from 43 to 15 of one hundred molecules, and the one in $J$ = 6 grows from almost nothing to 7. If a telescope sees the line from $J$ = 6 to 5 at all, the gas is not cold.
:::

To get a number, you need two lines and the strength of each. A line that starts at $J$ carries the more light, the more molecules sit in $J$, the faster they fall, and the larger the packet is. For a turning stick these things together give a simple rule. The light $F_J$ of the line from $J$ to $J-1$ goes with
$$ F_J \;\propto\; \nu_J^4\;J\;\mathrm{e}^{-E_J/kT} . $$ {#eq:sky-line-light}
The speed of the fall goes with $\nu^3$ and with $J/(2J+1)$ (Chapter 2), the packet brings one more $\nu$, and the $2J+1$ of the crowd cancels against the one below the line. For the first two lines the front factors are $2^4\times2 = 32$, and
$$ \frac{F_2}{F_1} = 32\;\mathrm{e}^{-\qty{11.06}{}\ \mathrm{K}/T} . $$ {#eq:sky-ratio-to-temperature}

Two lines from one cloud, one division, one logarithm, and you have the temperature of a place that no thermometer will ever reach. A third line tells you if you may believe it: the lines 1, 2 and 3 must give the same temperature (@fig:sky-three-lines).

::: figure fig:sky-three-lines {fig=p5-13-three-lines-one-temperature width=1}
The light of the second and of the third line, each divided by that of the first, against the temperature. For a thin cloud of one temperature. A pair of measured ratios must lie on one upright line. Calculated from @eq:sky-line-light.
:::

The rule has a limit that you know from the air. The cloud must be thin for its own light. Often it is not. Then you see only its last stop, the skin that looks to us, and the line tells the temperature of the skin and hides how much gas lies behind. In that case astronomers take the same line of a rarer kind, with $\ce{^{13}C}$ in place of $\ce{^{12}C}$. It is the trick of the thinner sample (Chapter 10).

## Lines that are pushed {#sec:sky-pushed}

The first line of carbon monoxide has 115.271 GHz [@jplco2026]. If it arrives with 115.240, has somebody measured badly? No. The number belongs to the molecule, and nothing out there can change it by this much. What can move the line is motion. You saw it in Chapter 10 with single molecules that fly in all directions, and there it made a line wide. When a *whole cloud* flies in one direction, the whole line moves.

::: law law:sky-doppler (The shift of a whole cloud) {evidence=xp:sky-two-directions lean="none: a law of nature, here for speeds far below that of light"}
If a cloud comes towards us with the speed $v$, its light arrives with a higher frequency. If it goes away, the frequency is lower. For speeds far below that of light
$$ \frac{\Delta\nu}{\nu} = \frac{v}{c} , $$ {#eq:sky-doppler}
where $v$ is counted positive for a cloud that comes. Only the part of the motion along our line of sight counts.
:::

::: experiment xp:sky-two-directions (One beam, seen from in front and from behind)
In 1938 Herbert Ives and G. R. Stilwell sent fast hydrogen particles through a tube and looked at the light of the hydrogen atoms in it. A small mirror let them see the same beam from two sides at once: how it came and how it went. Each line stood on the plate twice, moved one way in the first light and the other way in the second one [@wikipediaivesstilwell2026]. They wanted something finer, the small effect of the theory of relativity that is left when the two shifts are added. For us the large shift is enough.
:::

::: example ex:sky-turning-galaxy (Coming and going)
A galaxy turns. We see it from the edge. On one side the gas comes with 200 km/s, on the other side it goes with 200 km/s. How far is the line of 115.27 GHz moved?

*The sum.* Light runs 299,792 km in a second. So
$$ \Delta\nu = \qty{115.27}{}\ \mathrm{GHz}\times\frac{200}{\qty{299792}{}} = \qty{0.0769}{}\ \mathrm{GHz} = 77\ \mathrm{MHz}. $$
The light of one side stands 77 MHz higher, the light of the other side 77 MHz lower.

*What this means:* 77 of 115,271 parts sound like nothing. But a radio receiver separates lines that are a thousand times closer. A shift is the easiest thing to measure in all of this chapter.
:::

What does the whole galaxy look like, if the telescope cannot separate its sides? You get all shifts in one picture. Think of a turning ring. At the two ends the gas moves straight towards us or away. Near the ends it still does nearly the same: when you go some steps along the ring, the speed along our line changes little. So a large part of the ring has nearly the full shift, and only small pieces have a shift in between. The line gets *two horns* (@fig:sky-galaxy).

::: figure fig:sky-galaxy {fig=p5-13-turning-galaxy width=1 interactive=turning-galaxy}
A turning ring of gas and its line. The colours in the drawing only name the sides: solid comes, dashed goes. In the moving figure you choose the speed and the tilt. Seen from above, the ring has no speed along our line, and the horns fall together. Calculated for an invented galaxy.
:::

The distance of the horns tells the speed. If you know the tilt, you know how fast the galaxy turns, and from this how much mass holds it together. The outer parts of many galaxies turn nearly as fast as the inner ones, and the light that we see does not come from enough mass for this [@wikipediarotationcurve2026]. Nobody knows yet what the rest is. A shift of a line has asked the question.

::: check chk:sky-coming-or-going
@fig:sky-check-clouds shows the first line of carbon monoxide for three clouds. The thin upright line stands at the frequency of the table.

1. Which cloud comes towards us?
2. How fast does cloud C move, and in which direction?
3. Cloud B has a line that is wider than the others, but not moved. Give two things that could be the reason.
:::

::: figure fig:sky-check-clouds {fig=p5-13-check-coming-or-going width=1}
For @chk:sky-coming-or-going. Three invented clouds. The mark below is 20 MHz long.
:::

## Ten lines of a galaxy {#sec:sky-ten-lines}

The space telescope Herschel looked at the galaxy M82, in which many stars are being born, and it saw ten lines of carbon monoxide at once, from $J$ = 4 up to $J$ = 13 [@panuzzo2010]. A gas of 10 K could never show the thirteenth floor. It lies 503 K high.

Can one temperature explain all ten? Bring @eq:sky-line-light to one side. If you draw $\ln(F_J/\nu_J^4J)$ against the height of the level, a gas of one temperature gives a straight line, and it falls the more slowly the warmer the gas is. @fig:sky-m82 shows what came out.

::: figure fig:sky-m82 {fig=p5-13-data-ladder-of-a-galaxy width=1}
Ten measured lines of carbon monoxide of the galaxy M82, from the table of the open paper [@panuzzo2010]. Bars: the errors of the table. The two straight lines are gases of 46 K and of 75 K, laid through the first four and through the last five points. The authors say that a flux may be wrong by 30 percent more, because the telescope did not see all of the galaxy at once.
:::

The points bend. The first ones ask for 46 K, the last ones for 75 K. *There is no single temperature.* If each flux is wrong by 30 percent in its own way, the first number is uncertain by about 8 degrees and the second one by about 10, and the two still differ. And even the 75 are too low. In a gas as thin as this one, the molecules in the high levels fall by themselves before the next bump comes. So the high floors are emptier than Boltzmann allows, and the gas looks colder than it is. The authors built this into a larger model, and they found warm gas of about 500 K beside the cold gas of about 30 K that was known already [@panuzzo2010]. We could not have read the 500 out of our drawing. We could read that something is wrong with the one temperature, and that is worth much.

## How sure is each step? {#sec:sky-how-sure}

Now you have read a height, a temperature and a speed from far away. Not all of these sentences are equally hard. @fig:sky-how-we-know puts them in order.

::: figure fig:sky-how-we-know {fig=p5-13-what-we-know-how width=1}
What this chapter says, what stands behind it, and what could turn it over.
:::
