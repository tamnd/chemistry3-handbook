---
title: A Ring for Ammonia
---

Salt has sodium. Limestone has carbonate. Both are cheap, and both lie in the ground in mountains. Why not just let them swap?

$$ \ce{2NaCl + CaCO3 -> Na2CO3 + CaCl2} $$ {#eq:brn-wish}

This is the wish of two hundred years of chemists. Put limestone into salt water, and nothing happens, not in a week and not in a century. In fact the swap wants to go the other way. Mix a solution of soda ash with one of calcium chloride, and white limestone falls out at once. By the tables the wish costs about 47 kJ for each mole of soda [@wagman1968]. And yet, in the balance, a Solvay works does exactly this. How can it?

## Around the hill {#sec:brn-ring}

It does not go over the hill. It goes around it, and a third substance shows the way: ammonia. (Ammonia is a sharp gas that burns eyes and lungs [@njammonia2016]. It stays inside the plant.)

::: figure fig:brn-solvay {fig=t4-07-solvay-ring width=1}
The ring. Four boxes and one box with fire. Salt and limestone go in, soda ash and calcium chloride go out. The ammonia (violet) goes round and never leaves. So does half of the carbon dioxide. After: [@wikipediasolvay2026].
:::

Walk through the boxes and look only at who holds whom.

1. **The kiln.** Heat splits limestone: $\ce{CaCO3 -> CaO + CO2}$. Here the works pays for the hill, with fire.
2. **The tower.** Salt water that has taken up ammonia meets carbon dioxide, and a white powder falls out:

$$ \ce{NaCl + NH3 + CO2 + H2O -> NaHCO3 + NH4Cl} $$ {#eq:brn-tower}

3. **The drum.** The powder, sodium hydrogencarbonate, is heated and becomes soda ash: $\ce{2NaHCO3 -> Na2CO3 + CO2 + H2O}$. The carbon dioxide goes back to the tower.
4. **The slaker.** Lime from the kiln takes up water: $\ce{CaO + H2O -> Ca(OH)2}$.
5. **The still.** Lime pushes the ammonia out of its salt: $\ce{2NH4Cl + Ca(OH)2 -> 2NH3 + CaCl2 + 2H2O}$. The ammonia goes back to the tower.

Now add them, with the tower two times. Ammonia goes in twice and comes out twice. It cancels. Lime cancels, water cancels, and one of the two carbon dioxides cancels. What is left is @eq:brn-wish, the wish.

::: definition def:brn-solvay (Solvay process) {lean="none: a definition"}
The *Solvay process* makes soda ash from salt and limestone. Ammonia goes round in it and is not used up. Its waste is calcium chloride in water.
:::

::: figure fig:brn-ring-steps {fig=t4-07-ring-step-by-step interactive=ring-for-ammonia width=1}
The same ring, box by box, with a purse for the atoms. In the online book a slider moves from box to box and shows what the purse holds after each. The printed page shows the state after the tower.
:::

What did the ammonia *do*, if it comes back unchanged? It took the acid. Carbon dioxide in water is a weak acid, and it gives very few hydrogencarbonate ions as long as nothing takes the $\ce{H+}$ away. Ammonia takes it and becomes $\ce{NH4+}$. Later the lime takes it from there. So the ammonia carries hydrogen ions from the tower to the lime, trip after trip, like a truck. The strong base, lime, does the work at the end. It just cannot do it in the tower, for there it would throw the carbonate down as limestone, and we would be back at the start.

## Why does just this salt fall out? {#sec:brn-falls-out}

In the tower four kinds of ions swim in one water: $\ce{Na+}$, $\ce{NH4+}$, $\ce{Cl-}$ and $\ce{HCO3-}$. Two plus and two minus, so there are four salts that could fall out. The ring lives from the fact that only one does.

::: figure fig:brn-solubility {fig=t4-07-why-the-salt-falls-out width=1}
How much of each salt dissolves in 100 g of water. Sodium hydrogencarbonate is the lowest by far. Data: [@wikipediasolubilitytable2026].
:::

Table salt and ammonium chloride dissolve well, 36 and 37 grams at 20 °C. Ammonium hydrogencarbonate gives 22 grams. Sodium hydrogencarbonate, which you know as baking soda, gives only 10. Turn this into moles, and use the solubility product (@eq:sto-ksp). A salt that is alone in its water has as many plus as minus, so the product is the square of its solubility:

| Salt | g in 100 g of water, 20 °C | mol in 1 kg of water | product |
| --- | --- | --- | --- |
| $\ce{NaCl}$ | 35.9 | 6.14 | 37.7 |
| $\ce{NH4Cl}$ | 37.2 | 6.95 | 48.4 |
| $\ce{NH4HCO3}$ | 21.7 | 2.74 | 7.5 |
| $\ce{NaHCO3}$ | 9.6 | 1.14 | 1.31 |

Suppose the tower has brought 6 mol of each of the four ions into one kilogram of water. The product is 36 for every pair. For the two chlorides this is not enough, for they would stay dissolved up to 37.7 and 48.4. For the hydrogencarbonates it is far too much, and the one that is the furthest over its limit is the sodium salt: 36 against 1.31. It falls. Let $n$ mol of it fall, until $(6-n)^2 = 1.31$. Then $n = 4.86$, and so 81 percent of the sodium is out as a white powder. Is the ammonium salt still over its limit now? $6 \cdot 1.14 = 6.9$, and the limit is 7.5. It stays in the water, just so.

This is a model. In such a crowd of ions the products are not constant (@sec:sto-gypsum), and a real works gets less. But the reason is there, and it is a small one. A whole industry hangs on the fact that baking soda is a bit lazy about dissolving. Its cousin with potassium is not. So for potassium the ring does not work at all [@wikipedialeblanc2026].

## The tower {#sec:brn-tower}

Augustin Fresnel, who is famous for his work on light, saw the white powder in 1811. A British patent for it came in 1834, and in the years after it several people tried to make a works of it, with little luck. The reaction was right. The trouble was the *ammonia*. It was dear, and each leak in the ring cost money.

::: figure fig:brn-tower {fig=t4-07-tower-of-solvay width=1}
The idea of the tower: liquid goes down from plate to plate, and gas bubbles up through it. At each plate the gas meets a liquid that has seen less of it. Drawn without sizes.
:::

Ernest Solvay came to the problem in 1861 and, as it seems, did not know how many had tried it before him. He built a tower. Salt water with ammonia ran down in it, and carbon dioxide bubbled up. Such a tower runs day and night, and it is closed, so nothing gets out. This, and a good way to win the ammonia back, was his invention. The equation was not. In 1864 he and his brother had a works in Belgium, and by 1900 nine tenths of the soda of the world came from rings like his [@wikipediasolvay2026; @wikipedialeblanc2026]. The works of Leblanc could not keep up.

::: example ex:brn-leak (How tight must a ring be?)
Each mole of soda ash needs two moles of ammonia in the tower. How much ammonia goes round for one tonne of soda, and how much may get lost, if ammonia must not cost more than 1 percent of the soda?

$2 \cdot 17.03/105.99 = \qty{0.321}{t}$ of ammonia go round for each tonne. Say that ammonia costs 500 euros a tonne and soda ash 250 (invented prices). One percent of the soda is 2.50 euros, and this buys 5.0 kg of ammonia. So $5.0/321 = 1.6$ percent may leak on each round.

*Look back.* A ring that keeps 90 percent of its ammonia sounds good. But then 32 kg must be bought for each tonne of soda, for 16 euros. A recycle is only as good as its smallest leak.
:::

The ring has one stream for which nobody found a better place: the calcium chloride. A little of it is sold, to melt the ice on roads for example. Most of it ran away as salty water. At Solvay in the state of New York a works ran from 1884 to 1986, and it filled the land beside Onondaga Lake with white mud, one and a half tonnes for each tonne of soda. The lake became one of the dirtiest of the country [@wikipediasolvay2026]. Here you see the two sides of @eq:brn-wish once more. No chlorine flies away. But every chloride ion that came in with the salt must go out, and it goes with calcium.

In China Hou Debang turned this around in the 1930s. He did not free the ammonia with lime. He let ammonium chloride fall out and sold it as a fertilizer. So the ring has two products, and the ammonia must be bought new each time [@wikipediasolvay2026]. It is no better and no worse than the old one. It fits a country that needs nitrogen on its fields.

## Soda that is already there {#sec:brn-trona}

The best way to make a thing may be not to make it. In dry places old lakes have left a mineral that is nearly soda: trona, $\ce{Na2CO3.NaHCO3.2H2O}$. In 1938 a huge bed of it was found under Wyoming. One digs it out or dissolves it in the ground, heats it, cleans it, and has soda ash:

$$ \ce{2(Na2CO3.NaHCO3.2H2O) -> 3Na2CO3 + CO2 + 5H2O} $$ {#eq:brn-trona}

One tonne of soda takes 1.42 t of trona and gives off 0.14 t of carbon dioxide by this equation, besides that of the fire. There is no calcium chloride. The works in New York closed in 1986, and Wyoming was the reason [@wikipedialeblanc2026].

::: figure fig:brn-ground {fig=t4-07-soda-from-the-ground width=1}
Where the soda ash of 2024 came from, as areas. About a third was dug out, and nearly all of it in two countries. Data: [@usgssodaash2025], estimates.
:::

In 2024 the world made about 73 million tonnes of soda ash. 24 of them came out of the ground, almost all in the United States and Turkey, and 49 came from works [@usgssodaash2025]. The dug one takes less energy. Then why does anybody still run a ring? Because not every country has a lake that dried up long ago, and because soda is cheap and heavy, so the ship costs as much as the powder.

::: figure fig:brn-uses {fig=t4-07-uses-of-soda-ash width=1}
What the soda ash of the United States was used for in 2024. Data: [@usgssodaash2025].
:::

Nearly half of it becomes glass (@fig:brn-uses). Sand alone melts only at a white heat, and soda brings this down. So the next time you look out of a window, you look through salt that has changed its partner.

::: check chk:brn-ring-check (Follow one atom)
1. A sodium ion enters the works as salt. Name the boxes through which it goes, and say as what it leaves.
2. The same for a chloride ion.
3. The same for the nitrogen atom of an ammonia molecule. When does it leave?
4. A visitor says: "Ammonia is a raw material of this works." The director says: "It is a tool." Who is right, and what would change with Hou's way?
:::
