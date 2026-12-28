"""P5, Chapter 14, fig:unk-cards. The eleven cards of the lab, and a twelfth one with the rules."""

from _p5_14 import BLUE, FULL, GREY, figure, page, say, says, tint

H = 3.6
CARDS = (("carbon monoxide", "3.8", "no", "2143", ""), ("carbon dioxide", "1.6", "yes, at 668", "668, 2349", ""), ("nitrous oxide", "0.8", "yes, at 589", "589, 1285, 2224", ""),
         ("methane", "about 10", "yes", "1306, 3017", ""), ("ammonia", "about 20", "two", "931, 966, 3337", ""), ("water", "no order", "no", "1595, 3756", ""),
         ("hydrogen chloride", "about 21", "no", "2886", ""), ("hydrogen bromide", "about 17", "no", "2559", ""), ("acetylene", "2.4", "yes, at 730", "730, 3289", ""),
         ("nitrogen", "", "", "", "2330"), ("oxygen", "", "", "", "1553"))


@figure("p5-14-lab-wanted-cards", size=(FULL, H), kind="drawing",
        alt="Twelve cards in three rows. Eleven have the name of a gas, the distance of its teeth, whether it has a needle, and its strongest places. The cards of nitrogen and oxygen say no infrared light and give one Raman place. The twelfth card has the rules: one question each turn, only yes or no.")
def draw(c):
    page(c, FULL, H)
    for k in range(12):
        x, y = 0.1 + 3.33 * (k % 4), 6.35 - 2.83 * (k // 4)
        c.rounded_rect(x, y, x + 3.2, y + 2.65, 0.12, color=GREY if k < 11 else BLUE, width=0.8, fill="white" if k < 11 else tint(BLUE, 0.92))
        if k == 11:
            for i, t in enumerate(("The rules", "one question a turn", "only yes or no", "two witnesses", "for the name")):
                say(c, x + 0.15, y + 2.3 - 0.47 * i, t, color=BLUE if not i else "ink", size="small" if not i else "footnotesize")
            continue
        name, teeth, needle, places, raman = CARDS[k]
        say(c, x + 0.15, y + 2.3, name, color=BLUE)
        body = ("no infrared light", f"Raman: {raman}") if raman else (f"teeth: {teeth}", f"needle: {needle}", "strong places:", places)
        for i, t in enumerate(body):
            say(c, x + 0.15, y + 1.82 - 0.46 * i, t, size="footnotesize")
    says(c, 13.3, 0.25, "measured, rounded; all numbers in cm⁻¹")
