---
title: A power station that makes acid
---

In Pocatello in the state of Idaho a plant makes sulfuric acid and phosphoric acid. Since 1987 it has a steam turbine of 15.9 MW, and it sells about 72,000 MWh a year to the electric grid [@heatispower2026]. It burns no coal for this. How much of it is luck, and how much could every plant have?

## All that heat {#sec:cnt-all-that-heat}

::: example ex:cnt-steam (Steam for one tonne of acid)
One tonne of steam for a turbine takes about 2.8 GJ, from cold water to steam of 250 °C.

*If all the heat could be used*, one tonne of acid would bring $5.4/2.8 = 1.9$ t of steam.

*Look back.* The plant would make more steam than acid. In tonnes, a sulfuric acid plant would be first of all a boiler house. The word "if" carries the whole weight here.
:::

Can all of it be used? Heat of 900 °C can make steam for a turbine. Heat of 80 °C cannot. It can warm a house, if there is one near. So the first question to a heat is not how much there is. It is *how hot it is*.

::: figure fig:cnt-heat-by-temperature {fig=t4-06-heat-by-temperature width=1}
The heat of one tonne of acid, sorted by its temperature. Each bar is one cooler. The numbers are computed for our four beds, if the gas goes to the acid at 200 °C and the acid is cooled between 100 and 70 °C.
:::

Go along the gas of our plant and stop at each cooler (@fig:cnt-heat-by-temperature). From the fire to the first bed the gas cools from 924 to 420 °C and gives 1.7 GJ for each tonne. The three coolers between the beds give 0.9 GJ, and the gas behind the last bed 0.8. Together this is 3.4 GJ, all of it hotter than 200 °C. The remaining 1.9 GJ come out in the acid of the absorber, below 100 °C. So about two thirds can make steam, 1.2 tonnes for each tonne of acid. *The biggest step of all, water and trioxide, gives its heat too cold to be of much use.*

And now @sec:cnt-beds-and-coolers looks different. The coolers between the beds are there for the conversion. But they give away their heat at 440 to 615 °C, and this is the best heat of the plant after the fire. *Each cooler does two jobs at once.* The gas goes further, and the turbine runs.

## Who gives to whom? {#sec:cnt-who-gives}

A plant has streams that must be cooled and streams that must be warmed. It would be foolish to cool the first with river water and to warm the second with a gas flame.

::: definition def:cnt-heat-integration (Heat integration) {lean="none: it names a way to plan a plant"}
**Heat integration** means that the hot streams of a plant warm its cold streams. Fuel is bought only for the rest, and cooling water takes only what nobody can use.
:::

Two rules are enough for a small plant. First, *heat goes only downhill*: the giver must be hotter than the taker, at both ends of the exchanger, and by some 20 K, or the exchanger gets too large. Second, *do not waste height*: give the hottest heat to the one who needs it hottest.

::: figure fig:cnt-match-the-streams {fig=t4-06-match-the-streams width=1}
Six streams of a small plant with 200 tonnes of acid a day. On the left are three that must be cooled, on the right three that would like heat. Cover the lines, and join them yourself. The numbers are from our model, and the town is invented.
:::

Try it with @fig:cnt-match-the-streams. Only the gas from the fire can boil water at 250 °C all the way. The gas behind the last bed ends at 200 °C. It cannot do this, but it can warm the water for the boiler from 100 to 250 °C. The acid at 100 °C can do neither, and it can warm the town. Another choice would also work on paper: the gas from the fire warms the town. Then nothing is left for the boiler, and the plant buys its electricity. *Both plans use the same heat, and only one uses its height.*

::: figure fig:cnt-slide-one-line {fig=t4-06-slide-one-line width=1 interactive=cnt-slide-one-line}
All hot streams of the small plant as one line, and the water that becomes steam as another. The lower line may slide to the left and right, but it must stay below the upper one by 20 K. Where they come nearest, the plant is decided. On screen you slide it. This is a computed model.
:::

For many streams nobody joins lines by hand. One draws temperature against heat, all hot streams as one line and all cold ones as another (@fig:cnt-slide-one-line). Then one pushes the two together until they nearly touch. Where the lines overlap, heat goes from one to the other. What sticks out on the left goes to the cooling water, and what sticks out on the right must be bought. The place where they nearly touch is called the *pinch*, and Volume T8 makes a method out of it. Here it answers one question: 3.2 kg of steam a second is the most that the small plant can make. This is 1.4 tonnes for each tonne of acid, a little more than the gas gives by itself, because the acid can warm the first cold water.

## Heat as a product {#sec:cnt-heat-as-product}

The plant with 2000 tonnes a day has 125 MW of heat, and 80 MW of it are hot enough for steam. A turbine that turns a quarter of this into electricity gives 20 MW. The one in Pocatello has nearly 16, so our simple account has the right size. The quarter is a round number of ours.

::: figure fig:cnt-one-tonne-of-acid {fig=t4-06-one-tonne-of-acid width=1}
One tonne of sulfuric acid from sulfur. The masses follow from the equation and a conversion of 99.8 percent. The heat stands on the side of the products.
:::

In the box of @fig:cnt-one-tonne-of-acid the heat leaves, and this is rare among the great products. Ammonia, ethylene and chlorine all need energy, and their plants pay for it. Here energy comes out, and the bill has a plus. A neighbour often takes it before the turbine does. In Pocatello most of the steam goes to the phosphoric acid next door, where water must be boiled off, and only the rest makes electricity [@heatispower2026].

So the two rules of the plant agree. Cool the gas, because it then goes further. Cool it with something that needs the heat, because it then pays. A plant without coolers would lose the acid *and* the electricity.

::: check chk:a-power-station-that-makes-acid
1. Why can the 1.9 GJ of the absorber not make steam for a turbine?
2. In @fig:cnt-match-the-streams the gas behind the last bed gives 1.8 MW, and the water takes 1.5 MW. Where is the end of the gas now, at 200 °C or higher?
3. The lower line in @fig:cnt-slide-one-line is pushed to the right. What gets larger, the cooling water, the heat that must be bought, or both?
:::
