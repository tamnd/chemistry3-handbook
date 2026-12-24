"""F6, Chapter 6, fig:atw-table. The 21 lines of the table of 1803, with the sums and the formulas that we have put beside them."""

from _f6_06 import FULL, INK, SIMPLE, SLIP, SOURCE, TABLE, W, ch, figure, grid, page, rows, tidy, total


NAMES = {"H": "hydrogen", "N": "azote", "C": "carbone", "O": "oxygen", "P": "phosphorus", "S": "sulphur"}
FORMULA = {"NH": "NH", "HO": "HO", "PH": "PH", "NO": "NO", "CCH": "C2H", "CO": "CO", "NNO": "N2O", "NOO": "NO2", "SH": "SH", "COO": "CO2", "CCOH": "C2OH",
           "SO": "SO", "SOO": "SO2", "CHH": "CH2", "CH": "CH"}
NOWNAME = {"NH": "ammonia", "HO": "water", "PH": "phosphine", "NO": "nitrogen monoxide", "CCH": "ether", "CO": "carbon monoxide", "NNO": "dinitrogen oxide",
           "NOO": "nitrogen dioxide", "SH": "hydrogen sulfide", "COO": "carbon dioxide", "CCOH": "ethanol", "SO": "sulfur dioxide", "SOO": "sulfur trioxide",
           "CHH": "methane", "CH": "ethene"}


@figure("f6-06-table-of-1803", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A table with 21 lines and the columns name in 1803, printed weight, our sum, formula of 1803, and name today. On top "
            "stand six elements: hydrogen 1, azote 4.2, carbone 4.3, oxygen 5.5, phosphorus 7.2, sulphur 14.4. Then fifteen "
            "compounds, from ammonia 5.2 to olefiant gas 5.3. In thirteen of them the printed weight and the sum are the same. "
            "Two lines are orange: nitrous gas, printed 9.3, sum 9.7, and nitrous oxide, printed 13.7, sum 13.9.")
def table_of_1803(c):
    page(c, FULL, 3.6)
    step = 0.408
    ys = rows(9.1, step, 22)
    body = [[NAMES[k], (tidy(v), SOURCE), "", k, ""] for k, v in SIMPLE.items()]
    for name, printed, atoms in TABLE:
        own = round(total(atoms), 1)
        ink = INK if own == printed else SLIP
        words = name.replace("hydrogen from", "gas from")
        body.append([(words, ink), (tidy(printed), SOURCE if ink == INK else SLIP), (tidy(own), ink), (ch(FORMULA[atoms]), ink), (NOWNAME[atoms], ink)])
    grid(c, (0.05, 4.75, 6.6, 8.45, 10.2, W - 0.05), ys, body, head=["name in 1803", "printed", "our sum", "formula", "name today"])
    c.segment((0.05, ys[7]), (W - 0.05, ys[7]), color=INK, width=0.9)
