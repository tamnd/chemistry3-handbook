---
title: What temperature counts
---

You have two laws for one box. The first came from balances, gauges and warm water. The second came from forty balls and a list of hits. Put them side by side:

$$ pV = Nk_\mathrm{B}T \qquad\text{and}\qquad pV = \tfrac13\,Nm\,\overline{v^2}. $$

The left sides are the same. The first law knows the temperature and nothing of molecules that fly. The second knows how the molecules fly and nothing of temperature. If both describe the same gas, one must be a translation of the other.

:::: derivation der:gas-temperature (What a thermometer shows)
1. *The same box.* Both right sides are equal to $pV$, so they are equal to each other. This is @eq:gas-ideal-count beside @eq:gas-hits:
$$ \tfrac13\,Nm\,\overline{v^2} = Nk_\mathrm{B}T. $$
2. *One molecule.* The number $N$ stands on both sides. Divide by it. What is left speaks of one molecule: $\tfrac13 m\,\overline{v^2} = k_\mathrm{B}T$.
3. *An energy you know.* The energy of motion of a ball is $\tfrac12 mv^2$. To get the factor one half, multiply both sides by $\tfrac32$:
$$ \tfrac12 m\,\overline{v^2} = \tfrac32\,k_\mathrm{B}T. $$ {#eq:gas-kinetic}
::::

Read the right side slowly. It holds a constant and the temperature. There is no pressure in it, no size of the box, and above all *no name of a gas*. At one temperature a molecule of any gas has the same mean energy of flight. This is what a thermometer in a gas counts: the energy with which the molecules fly, averaged over the crowd. The gases may also share one box. Each one then has its own partial pressure, as if it were there by itself, so the same steps hold for each. In @fig:gas-two-gases-one-temperature five gases show both sides of it.

::: figure fig:gas-two-gases-one-temperature {fig=p1-13-two-gases-one-temperature width=1}
Five gases at 25 °C. The speeds belong to the mean of $v^2$, and they differ. The energy of flight for each molecule is the same in all five.
:::

::: example ex:gas-speeds (Nitrogen in your room)
At $T = \qty{298.15}{K}$ the mean energy of flight of one molecule is
$$ \tfrac32 \times \const[7]{k_B} \times T = \qty{6.17e-21}{J}. $$
For the speed, solve @eq:gas-kinetic for $\overline{v^2}$ and take the root. A mole of molecules has the mass $M = N_\mathrm{A}m$, and $R = N_\mathrm{A}k_\mathrm{B}$, so $3k_\mathrm{B}T/m = 3RT/M$. For nitrogen, with $M = \qty{28.014}{g/mol}$,
$$ \sqrt{\frac{3 \times \const[4]{R} \times T}{M}} = \qty{515}{m/s}. $$
The last section got the same speed from a balance and a gauge, and there no thermometer was needed.
:::

::: lean der:gas-temperature
**A computer checked this.** This speed belongs to the mean of $v^2$, and it is not the mean speed. Lean checked that the mean speed of a crowd is never above $\sqrt{3k_\mathrm{B}T/m}$. As soon as two molecules have different speeds, it is below. @eq:gas-kinetic went in as it is, and the proof uses nothing about the shape of the crowd. @fig:gas-three-speeds shows both speeds for nitrogen.
:::

For a mole the energy of flight is $\tfrac32RT$, or 3.72 kJ at 25 °C. That is enough to lift a bag of one kilogram 380 m high. Every mole of the air in your room carries this energy all the time, and you notice nothing of it, because it goes in all directions at once.

Three remarks keep the rule honest. Molecules also turn and shake, and that energy is not in $\tfrac32k_\mathrm{B}T$. Here only the flight counts. The rule is about the *mean* of a crowd, so one molecule has no temperature. And at 0 K the formula says that all flight ends. No gas gets that far. All of them become liquid or solid before, and in a solid some shaking stays even near 0 K.

## The riddle of the heavy molecule

A molecule of carbon dioxide has 11.0 times the mass of a helium atom, and still the two gases press alike. Now you can take the riddle apart.

The energies are the same, so the heavy molecule must be slower. In $\tfrac12mv^2$ a mass of 11.0 times is made up by a $v^2$ that is 11.0 times smaller. The speed is then smaller by $\sqrt{11.0} = 3.32$. The push of one hit is $2mv_x$: the mass makes it 11.0 times larger, and the speed 3.32 times smaller. What remains is a push 3.32 times as hard. But the slow molecule also needs 3.32 times as long for its way to the wall and back. It hits harder, and it comes less often, by the same factor. The wall feels no difference. @fig:gas-heavy-and-light-hits shows the two lists of hits.

::: figure fig:gas-heavy-and-light-hits {fig=p1-13-heavy-and-light-hits width=1}
The same number of molecules, the same box and the same temperature, for the same short time. Each mark is one hit with the mean push, and the push of helium counts as 1. Put all the marks of one list on top of each other, and both towers are 40 high. The times are drawn by chance.
:::

That answers the last question of the Predict at the start of the chapter. The helium is faster. On the wall the two boxes push alike.

## How fast is that?

Speeds of hundreds of metres in a second are hard to believe for air that lies still in a room. @fig:gas-ladder-of-speeds puts them beside speeds that you know.

::: figure fig:gas-ladder-of-speeds {fig=p1-13-ladder-of-speeds width=1}
Speeds on a ruler where each long mark is ten times the one before. Below the line are molecules at 25 °C. Sound is given for air at 15 °C [@noaa1976, Table III]. A thing that starts from the ground at 11.2 km/s, with no air in its way, leaves the Earth for good [@nasaearth2024].
:::

Look at the sound. It runs at 340 m/s, about 0.7 times as fast as the molecules of the air. That is no accident. Sound is news about a push, and the only messengers are the molecules. News cannot travel faster than those who carry it. In helium the messengers are fast, and so is the sound. That is why a voice sounds so odd when the throat is full of helium. Do not try it: a lung full of helium holds no oxygen.

At the right end stands the speed for leaving the Earth. Hydrogen is far below it. But @eq:gas-kinetic gives only a middle value. If a few molecules in a crowd are much faster than the rest, some of them can escape. Remember this when you meet the next section.

## Fast molecules, slow smells

Someone opens a bottle of perfume at the other end of the room, five metres away. The molecules fly at hundreds of metres in a second. Do you smell it after a hundredth of a second? You know that you do not. What holds the molecules up?

The others do. First, how much room is there between them?

::: example ex:gas-distance (From one molecule to the next)
At $T = \qty{298.15}{K}$ and $p = \const[4]{p_std}$ each molecule has, on average, the volume $V/N = k_\mathrm{B}T/p$ for itself. Think of this volume as a cube. Its edge is
$$ \sqrt[3]{\frac{\const[7]{k_B} \times T}{p}} = \qty{3.45}{nm}. $$
Seen as a ball, a molecule of air has a diameter of about 0.365 nm [@noaa1976, p. 4]. So the neighbours are nine to ten diameters away. @fig:gas-one-cube-each shows cube and molecule to one scale.
:::

::: figure fig:gas-one-cube-each {fig=p1-13-one-cube-each width=0.8}
The room of one molecule of air. The blue ball is the molecule, and the pale balls only measure the edge: nine of them fit side by side, and a small gap is left. In a real gas the molecules are not in the middle of such cubes. They are anywhere.
:::

That sounds roomy. But a molecule sweeps a lane through the crowd as it flies, and sooner or later somebody stands in the lane. In air at sea level it gets 66 nm far, about 180 times its own size. @fig:gas-a-lane-through-the-crowd shows the lane to scale. Then it hits another one and flies off in a new direction. This happens 6.9 billion times in a second [@noaa1976, Table II]. @fig:gas-smell-is-slow follows one molecule through 400 hits.

::: figure fig:gas-smell-is-slow {fig=p1-13-smell-is-slow width=0.8}
A simulated way of one molecule of air. It has 400 hits behind it and has flown 26.5 µm. The arrow shows how far it got: 1.5 µm.
:::

::: figure fig:gas-a-lane-through-the-crowd {fig=p1-13-a-lane-through-the-crowd width=1}
A slice of air, 3.45 nm thick, with the molecules and the gaps to one scale. The places are simulated. The lane is as wide as two molecules, because it is closed for the middle of any other one. Molecules that lie in front of the lane or behind it are left out.
:::

The molecule forgets at each hit where it was going. How far does such a drunken walk lead? It is the walk of the coins from @sec:grains-that-never-rest, now in all directions. Say each flight has the length $l$. After one flight the distance is $l$. The next flight goes in any direction: sometimes away from the start, sometimes back. Think of the square of the distance. A flight adds $l^2$ to it, and also a term that is as often positive as negative. In the mean this term is zero, and only $l^2$ stays. After $n$ flights the square of the distance is $nl^2$, and the distance is

$$ \sqrt{n}\;l. $$ {#eq:gas-walk}

For 400 hits that is $20 \times 66\ \text{nm} = 1.3$ µm. This holds when all flights have one length. In the figure they differ, as in a real gas. A few long flights then count for much in the squares, the mean of the squares doubles, and the distance is 1.9 µm. The molecule in the figure stayed a little behind that.

For your five metres the molecule needs $\sqrt n = 5\ \text{m}/66\ \text{nm}$, about 75 million. So $n$ is the square of it, $5.7\times10^{15}$ hits, and at 6.9 billion hits a second they take more than nine days. With flights of different lengths the square grows twice as fast, and half of that time is enough. It is still days. A large molecule of a perfume is even slower.

But you smell the perfume within a minute or so. So the molecules did not walk. They rode. The air of a room is never still. Warm air rises from your body and the lamp, and people walk about. A draught of 10 cm in a second is a gentle one, and it carries the whole crowd over five metres in 50 seconds. Molecules do the last short piece on foot. In a closed tube, where the air stands still, the same kind of count gives some ten minutes for 10 cm, and most of a day for one metre. @fig:gas-walk-or-ride has both ways to travel.

::: figure fig:gas-walk-or-ride {fig=p1-13-walk-or-ride width=1}
How far a molecule of air gets, on foot and with a draught of 10 cm in a second. Each step on the two scales is a factor. The walk is counted along a closed tube. Ten times as far takes the draught ten times as long, and the walk a hundred times.
:::

::: check chk:what-temperature-counts
1. One balloon holds neon and another one argon, both at 20 °C. Which atoms have more energy of flight in the mean? Which are faster?
2. You heat a gas from 300 K to 1200 K. By which factor does the mean energy of flight grow, and by which factor the speed?
3. Sulfur hexafluoride, $\ce{SF6}$, has the molar mass 146 g/mol. About how many times slower are its molecules than those of hydrogen?
4. A molecule has got 1 µm away from its start in a certain time. How far does it get, in the mean, in 100 times that time?
:::
