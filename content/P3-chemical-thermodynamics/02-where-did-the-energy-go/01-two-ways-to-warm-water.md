---
title: Two ways to warm water
---

Two pieces of lead hang on a string in a cellar in England. Each has a mass of 13 kg, like a big bucket of water. They sink slowly, 160 cm in 26 seconds, and the string turns a paddle wheel of brass in a pot of water (@fig:acc-joule-apparatus). When the lead has arrived on the floor, the wheel comes off the string, the lead is wound up again, and the fall begins anew. Twenty times. All this takes 35 minutes, and then James Prescott Joule looks at a thermometer. The water has become warmer by about a third of a degree.

## A fall that you can count {#sec:acc-fall}

Why would a man do that? Because everything in this machine can be counted. The lead has a mass, the fall has a height, and the water has a mass and two temperatures. Nothing burns, and nothing is hot. If the water gets warm, the falling lead is the reason, or the air of the cellar. Joule could measure the part of the air on its own.

::: figure fig:acc-joule-apparatus {fig=p3-02-joule-apparatus width=1}
The machine of Joule, simplified from his description [@joule1850]. The vanes on the wall of the pot stop the water from turning with the wheel.
:::

You know the work from physics. When a weight sinks, gravity does the work $w = mgh$. The lead does not get faster on the way, so it does not keep this energy as motion. It goes along the string into the paddle, and the paddle pushes the water. The water swirls, hits the fixed vanes and comes to rest.

::: example ex:acc-joule-1850 (The number of Joule, from his own table)
*The system.* The water in the pot. We count the pot and the wheel as a bit more water, as Joule did: 6.041 kg of water and metal that is worth 0.275 kg, together \qty{6.316}{kg}.

*What crosses the border.* Work, along the axle of the wheel. Heat goes through the wall too, because the air of the cellar has not exactly the same temperature. Joule measured this with the wheel at rest and took it away.

*The work.* The two pieces of lead have together \qty{26.32}{kg}. In twenty falls they sink by \qty{32.0}{m}:
$$ w = \qty{26.32}{kg} \times \qty{9.81}{m/s^2} \times \qty{32.0}{m} = \qty{8262}{J}. $$
A small part is lost in the pulleys. With this and two smaller corrections Joule comes to \qty{8226}{J}.

*The warming.* The mean of forty experiments is 0.5632 °F, and this is \qty{0.313}{K}.

*The number.* To warm 1 g of water by 1 K takes
$$ \frac{\qty{8226}{J}}{\qty{6316}{g} \times \qty{0.313}{K}} = \qty{4.16}{J/(g.K)}. $$

*A look back.* Today's value is 4.19 for water of this temperature. A man with weights and strings missed it by less than one percent.
:::

Look at the size of the effect. The lead falls as far as from the tenth floor of a house, and the water in the pot gets warmer by a third of a degree. No cook has ever noticed that soup gets warm by stirring. Now you know why. One fall of 1.60 m warms the water by 0.016 K (@fig:acc-paddle).

::: figure fig:acc-paddle {fig=p3-02-paddle-in-water width=0.98 interactive=paddle-in-water}
The account of one fall. The lead loses 413 J, and the water gains as much. The losses in the pulleys are left out here.
:::

Joule could read his thermometer to 1/200 of a degree Fahrenheit, with the bare eye. This was the reason why he could do it at all. Even so, one experiment is a shaky thing. In @fig:acc-forty you see all forty. The lowest is 0.543 °F, the highest 0.591 °F. Would you have believed him after three of them?

::: figure fig:acc-forty {fig=p3-02-forty-experiments width=0.98}
The forty rises of the temperature after the correction for the air of the room, from the table of 1850 [@joule1850]. The line is their mean, 0.563 °F. The band has the width of one standard deviation on each side, 0.009 °F.
:::

After forty experiments the scatter has nearly averaged out. The mean has an uncertainty of 0.0014 °F, or 0.3 percent. But the average cannot help against a fault that is in all forty. A thermometer with a wrong scale is such a fault. Joule knew another one: the machine trembled and made a noise, and both carried a little energy away.

## One number for every way {#sec:acc-one-number}

Maybe this is a property of water and brass. So Joule changed everything that he could. He stirred mercury with a wheel of iron. He rubbed two pieces of cast iron against each other. He changed the weights. Each time he asked the same question: how much work would warm one gram of *water* by one degree with this heat?

The five numbers lie within half a percent of each other (@fig:acc-five-numbers). It does not matter what is rubbed or stirred. It does not matter how fast the lead falls. A certain amount of work always gives the same warming. Older experiments had shown that work makes things warm. That *how much* is fixed was new.

::: figure fig:acc-five-numbers {fig=p3-02-five-numbers-of-joule width=0.96}
The five results of 1850, converted to joules for one gram of water and one kelvin [@joule1850]. The dashed line is the value of today for water at 14 °C, 4.19.
:::

You have used this number for years. The 4.18 J in every calculation of heat is the number of Joule, and the unit of energy has his name. Before him heat had a unit of its own, and work had another one. When the exchange rate between two currencies never changes, there is no reason to keep both.

::: example ex:acc-falling-sand (One hundred falls in a tube)
*The system.* The sand in the tube of the question under "Predict". The tube is held in the hands, and somebody turns it 100 times.

*What crosses the border.* The hand lifts the sand by half a metre at each turn. This is work. Then the sand falls and crashes on the bottom, and the energy spreads among the grains. Heat we leave out for now.

*The work for each kilogram.* $100 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m} = \qty{490}{J/kg}$.

*The warming.* Sand is quartz. One gram of quartz needs \qty{0.742}{J} for one kelvin [@robie1995]. So
$$ \Delta T = \frac{\qty{490}{J/kg}}{\qty{742}{J/(kg.K)}} = \qty{0.66}{K}. $$

*A look back.* The mass has cancelled: more sand takes more work, and it also needs more to get warm. A kitchen thermometer shows steps of 0.1 °C, so it could see this. Water would warm by only 0.12 K, because each gram of water needs 5.6 times as much.
:::

## Stirred or heated? {#sec:acc-stir-or-heat}

Now comes the question of the chapter. Two cups stand on a table. In each are 250 g of water at 21 °C. One hour ago both had 20 °C. One was stirred with a paddle for a long time, and the other stood on a warm plate for a few seconds. Somebody has mixed up the labels (@fig:acc-stir-or-heat). Can you find out which is which?

::: figure fig:acc-stir-or-heat {fig=p3-02-stir-or-heat width=0.98}
Two ways to one state. On both ways 1045 J have crossed the border of the water. Afterwards nothing in the cup tells which way it was.
:::

You cannot. Both cups have the same mass, the same pressure and the same temperature, so they are in the same state (@sec:a-state-in-few-numbers). They boil at the same point, they taste the same, and they give the same 1045 J when they cool again. The water does not remember if a paddle or a plate has done it.

So there is something in the water that has grown by the same amount in both cups. It is not heat, because the stirred cup has never been in contact with anything warmer. It is not work either, for nobody has pushed the other cup. It needs a name of its own, and the next section gives it one.

::: check chk:two-ways-to-warm-water
1. Joule let the lead sink slowly. Why would a free fall have spoiled the experiment?
2. A waterfall is 50 m high (@fig:acc-check-fall). By how much is the water warmer at the foot, if no heat passes to the air and nothing evaporates?
3. Would the answer change if twice as much water came down each second?
4. You stir a cup of tea to cool it, and it does get colder. Does this speak against Joule?
5. Somebody says: "The stirred cup contains work, and the other one contains heat." What would you ask?
:::

::: figure fig:acc-check-fall {fig=p3-02-check-fall-of-water width=0.86}
For question 2. How large is the difference between the two temperatures?
:::

Lead on a string, a paddle and a thermometer have led us to a quantity that belongs to the water and not to the way. Now we can write the account.
