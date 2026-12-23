"""E1, Chapter 7, fig:bak-old-recipe-line. A page of an invented family cookbook with the line of the opening."""

from _e1_07 import page

from chb.figlib import BACK, FULL, figure

H = 2.7
PAPER, INK, LINE = "#FBF5E6", "#5B3A1E", "#C9B48A"


@figure("e1-07-old-recipe-line", size=(FULL, H), kind="drawing",
        alt="An open page of an old cookbook. Its head says Plain cake. Some lines give flour, butter, eggs and sugar. A framed line says: Take one spoon of "
            "soda and some sour milk. If the milk is sweet, take the powder from the tin.")
def old_recipe_line(c):
    page(c, FULL, H)
    c.path([(0.5, 0.15), (12.9, 0.15), (12.9, 6.6), (0.5, 6.6)], closed=True, color=LINE, width=1.0, fill=PAPER, layer=BACK)
    c.segment((1.5, 0.15), (1.5, 6.6), color="#D9A9A0", width=0.7, layer=BACK)
    for y in (5.05, 4.35, 3.65, 1.05, 0.5):
        c.segment((1.7, y - 0.27), (12.6, y - 0.27), color=LINE, width=0.4, layer=BACK)
    c.text((1.8, 5.95), r"\textit{Plain cake}", pos="right", gap=0, size="Large", color=INK)
    rows = (("half a pound of flour", "a quarter of butter"), ("two eggs", "sugar, as you like it"), ("one lemon, only the skin", "a pinch of salt"))
    for y, (left, right) in zip((5.05, 4.35, 3.65), rows, strict=True):
        c.text((1.8, y), rf"\textit{{{left}}}", pos="right", gap=0, color=INK)
        c.text((7.4, y), rf"\textit{{{right}}}", pos="right", gap=0, color=INK)
    c.rounded_rect(1.75, 1.45, 12.6, 3.2, 0.15, color="accent", width=1.6, fill="white", layer=BACK)
    c.text((2.05, 2.72), r"\textit{Take one spoon of soda and some sour milk.}", pos="right", gap=0, size="large", color=INK)
    c.text((2.05, 1.97), r"\textit{If the milk is sweet, take the powder from the tin.}", pos="right", gap=0, size="large", color=INK)
    c.text((1.8, 1.05), r"\textit{Fill the form at once and put it in the oven.}", pos="right", gap=0, color=INK)
