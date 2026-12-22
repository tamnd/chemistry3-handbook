---
title: Slow ones and fast ones
---

So far the speeds came out of a formula. Nobody had measured one. In 1920 Otto Stern set out to do it, with a wire, a slit and a brass plate [@stern1920].

He covered a thin platinum wire with silver and let a current heat it in a vacuum. Silver atoms fly off the hot wire in all directions. A slit lets a narrow beam through, and the beam paints a fine line on the cool plate. Wire, slit and plate are fixed to one frame, and the frame can turn. Now let it turn while the atoms are on their way. An atom flies straight on, and meanwhile the plate moves. So the atom lands behind the mark, as in @fig:gas-silver-on-a-turning-plate. The slower the atom, the further behind.

::: figure fig:gas-silver-on-a-turning-plate {fig=p1-13-silver-on-a-turning-plate width=1}
Stern's experiment, seen from above and not to scale. (a) The frame stands still. (b) The frame turns while the atom flies from the slit to the plate. Dashed: where the frame was. (c) A drawing of the lines on the plate, after the numbers in his report.
:::

::: experiment xp:gas-stern (A line of silver that moves)
The frame turned 25 times in a second, and the wire stood 6 cm from the plate. The slit turned with the frame, so only the last short piece of the way counts, from the slit to the plate. The line moved by 0.35 to 0.40 mm. When the frame turned the other way, the line moved to the other side. From this and the places of wire, slit and plate Stern found speeds of 560 to 640 m/s, with an error of 10 to 15 percent [@stern1920, p. 54]. For silver atoms at the heat of the wire, about 1200 °C, @eq:gas-kinetic gives 584 m/s.
:::

This looks like a perfect ending, and it was not one. Einstein read the report and saw a flaw. Fast atoms leave a hot surface more often than slow ones, so a beam holds more fast atoms than the gas does. In the beam the speed should be 15 percent higher, 672 m/s. Stern agreed, and he said so in print. By then he had turned the frame faster, up to 45 times in a second, and had found 643 and 675 m/s [@stern1920a].

But look at (c) again. There is something that no mean can tell you. The moved line was *paler and wider* than the line at rest. If all atoms had one speed, the line would move and stay sharp. A line that is smeared out holds many speeds, slow ones on its far side and fast ones on its near side.

## The curve of the speeds

How many molecules are slow, and how many are fast? James Clerk Maxwell found the answer in 1860, long before anybody could test it. In @fig:gas-speeds-by-the-box 1000 molecules of nitrogen are sorted into bins by his rule. The picture is of the kind you know from the heights in a school: a few small ones, a few tall ones, and most in the middle.

::: figure fig:gas-speeds-by-the-box {fig=p1-13-speeds-by-the-box width=1 interactive=speeds-by-the-box}
How 1000 molecules of nitrogen share the speeds at 300 K, calculated with Maxwell's rule. Each bar is 100 m/s wide. The line is the same rule without bins.
:::

The curve comes from two things that pull against each other. The share of the molecules at the speed $v$ goes as

$$ v^2 \times \mathrm{e}^{-mv^2/(2k_\mathrm{B}T)}. $$ {#eq:gas-maxwell}

The first factor counts the ways to have the speed $v$. The arrow of a velocity can point anywhere, so its tip can lie anywhere on a ball with the radius $v$, as in @fig:gas-tips-on-a-ball. The surface of that ball grows as $v^2$. To stand almost still there is only one way, and to be fast there are many. The second factor is the price. A high speed takes much energy from the crowd, and such a share is rare. At low speeds the first factor wins, and at high speeds the second. Between them is the top, for nitrogen at 300 K at 422 m/s. Now go to twice this speed, as in @fig:gas-ways-times-price. There are four times as many ways, but the price cuts the share to a twentieth. Together that leaves a fifth.

::: figure fig:gas-tips-on-a-ball {fig=p1-13-tips-on-a-ball width=1}
The first factor as a picture. Each arrow is a velocity, and each dot is a place where its tip may lie. The dots have the same distance from each other in both pictures. The ball of twice the speed has four times as many, although all the arrows on it are only twice as long.
:::

::: figure fig:gas-ways-times-price {fig=p1-13-ways-times-price width=1}
The two factors of @eq:gas-maxwell and their product, for nitrogen at 300 K. The points stand at 422 and 844 m/s, and the words compare the second point with the first. Each graph has its own scale upward.
:::

The curve is not even on both sides. Its right side is longer, so the mean lies to the right of the top, at 476 m/s. The speed that belongs to the mean energy lies still further right, at 517 m/s, because the square gives the fast ones more weight. @fig:gas-three-speeds marks all three. Texts give one or another of these three as "the speed" of a molecule. They are not in conflict, but you should ask which one is meant.

::: figure fig:gas-three-speeds {fig=p1-13-three-speeds width=1}
Three speeds for one gas, nitrogen at 300 K. The most common speed stands under the top. The long side on the right pulls the mean away from it, and the mean of the squares still more. The share is given for each m/s.
:::

Nobody hands out these speeds. When two molecules meet, one may go away faster and the other slower. After its next hit the fast one may be slow. Each molecule wanders all over the curve in a billionth of a second or so, and the curve stays where it is.

What happens to the curve when you heat the gas? @fig:gas-three-temperatures shows it for a cold gas, a gas in a warm room and a hot one.

::: figure fig:gas-three-temperatures {fig=p1-13-three-temperatures width=1}
Nitrogen at three temperatures. The area under each curve is the same, because it stands for all the molecules. The point on each curve marks the mean speed.
:::

The curve moves right, gets wide and gets low. Now compare two numbers. From 300 K to 1000 K the mean speed grows from 476 to 869 m/s, less than two times. But the molecules above 1000 m/s grow from 11 in 1000 to 338 in 1000. That is 32 times as many. A small shift of the middle is a large change far out. In @fig:gas-above-one-kilometre you can count it.

::: figure fig:gas-above-one-kilometre {fig=p1-13-above-one-kilometre width=1}
One thousand molecules of nitrogen, sorted by speed. The orange ones fly faster than 1000 m/s. The mean speed is not even twice as large at 1000 K, and the orange part is 32 times as large when you count with exact shares.
:::

Is the shape of the curve true? You can test it when you let only one speed through at a time. @fig:gas-slotted-disc shows how. Two discs turn on one axle, 10 cm apart, 100 times in a second. The slot of the second disc is 10 degrees behind the first one. It is in place 0.28 ms later, so only atoms at 360 m/s get through. Turn faster or slower, and count again.

::: figure fig:gas-slotted-disc {fig=p1-13-slotted-disc width=1}
A gate for one speed. The beam passes the first slot, and it passes the second one only when the flight over the distance $l$ takes as long as the turn. A slow atom comes too late, and a fast one too early.
:::

In 1955 R. C. Miller and P. Kusch did this with the vapours of potassium and thallium. In place of two discs they had a spiral gate, which lets more atoms through. From 0.3 to 2.5 times the most common speed, they counted what a gas with Maxwell's curve must send out [@miller1955].

## The far end of the energies

In chemistry the fast end is the part that counts. Two molecules that meet softly bounce apart. To break a bond in a meeting takes far more than the mean energy. So ask in this way: of all meetings, which share brings at least the energy $E$?

The answer is a statement about a whole crowd, about how it shares its energy. This sharing out is the **energy distribution** of the gas. We take the energy with which two molecules run straight at each other, and give it for one mole of meetings.

::: model mod:gas-tail (The share of the hard meetings) {lean="none: a statement about a real gas, with a rule that is stated and not derived here"}
- The molecules are small hard balls, and the gas has one temperature.
- Of all meetings, the share whose energy along the line between the two centres is above $E$ is
<!-- chb:allow U004 the energy is given for one mole of meetings -->
$$ \mathrm{e}^{-E/(RT)}. $$ {#eq:gas-tail}
:::

We state this rule here and do not derive it. It follows from Maxwell's curve, when you sort the meetings by the speed at which the two run at each other. @fig:gas-energy-shares shows how the meetings share the energy. To use the rule, look at $RT$. At 25 °C it is 2.48 kJ/mol, and this is also the mean energy of such a meeting. The rule then says something simple: each further 5.7 kJ/mol costs a factor of ten.

::: figure fig:gas-energy-shares {fig=p1-13-energy-shares width=1}
The energies of the meetings at 298 K and at 308 K. Over most of the range you cannot tell the curves apart. Beyond 10 kJ/mol they are drawn again, twenty times as high, with the area shaded. There the warmer gas is ahead: 2.02 percent of its meetings are above 10 kJ/mol, against 1.77 percent.
:::

Ten degrees more make the molecules only 1.7 percent faster. Now go out along the tail, as in @fig:gas-tail-table. Above 50 kJ/mol the ten degrees nearly double the share, and above 100 kJ/mol it becomes 3.7 times as large.

::: figure fig:gas-tail-table {fig=p1-13-tail-table width=1}
The share of the meetings above four energies, at 298 K and at 308 K. Each line of the grid is a thousand times the one before. On the right: how many times larger the share is at 308 K.
:::

::: example ex:gas-tail (One hard hit in a year)
A molecule in the air has about 7 billion meetings in a second. Say that a reaction needs 100 kJ/mol. At $T = \qty{298.15}{K}$ the share of the meetings above \qty{100}{kJ/mol} is
$$ \mathrm{e}^{-\frac{\qty{100}{kJ/mol}}{\const[4]{R} \times T}} = \qty{3.03e-18}{}. $$
So one molecule waits for $1/(7\times10^9 \times 3.03\times10^{-18})$ seconds, or $4.7\times10^7$ s, before such a hit comes. That is a year and a half. At 308 K the wait is five months. For 50 kJ/mol the molecule has 12 such hits in each second.
:::

This is why milk goes in the fridge, and why a few degrees matter to a chemist. The mean of the crowd hardly notices them. The few at the far end decide, and their number changes fast. Volume P2 builds the speed of reactions on this rule.

::: check chk:slow-ones-and-fast-ones
1. In Stern's experiment the plate turns to the left. On which side of the line are the fast atoms: near the old mark or far from it?
2. Two curves for nitrogen are drawn in one graph. One has a higher top than the other. Which one belongs to the hotter gas?
3. At 25 °C the share of the meetings above 10 kJ/mol is 1.8 percent. Estimate the share above 21.4 kJ/mol without a calculator.
4. A friend says: "At 300 K all nitrogen molecules fly at 517 m/s." Correct the sentence.
5. Can you say that one molecule is hot?
:::
