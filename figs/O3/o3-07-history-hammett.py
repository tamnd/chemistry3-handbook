"""O3, Chapter 7, fig:ham-history. The years of the equation, from the records of the papers."""

from _o3_07 import FULL, GREY, figure, page, say


@figure("o3-07-history-hammett", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="A line of years. 1935 first paper of Hammett. 1936 esters of Ingold and Nathan. 1937 second paper of Hammett. 1940 Physical Organic "
            "Chemistry, his textbook. 1958 the second ruler, sigma plus, of Brown and Okamoto. 1968 a split in two parts by Swain and Lupton. "
            "1991 the large survey of Hansch, Leo and Taft.")
def history(c):
    page(c, FULL, 2.6)
    y0, step = 2.75, 0.42
    events = [(1935, 1.2, ["Hammett,", "first paper"], 1), (1936, 1.45, ["Ingold and Nathan,", "esters"], -1),
              (1937, 3.35, ["Hammett,", "second paper"], 1), (1940, 4.1, ["his textbook"], -1),
              (1958, None, ["Brown and Okamoto,", r"$\sigma^+$"], 1), (1968, None, ["Swain and Lupton,", "a split in two"], -1),
              (1991, None, ["Hansch, Leo, Taft,", "a survey"], 1)]
    c.arrow((0.9, y0), (12.9, y0), color=GREY, width=1.4)
    for year, at, lines, side in events:
        x = 1.2 + 11.4 * (year - 1933) / 63
        at = x if at is None else at
        c.path([(x, y0), (x, y0 + side * 0.25), (at, y0 + side * 0.6), (at, y0 + side * 0.8)], color=GREY, width=0.8)
        c.circle((x, y0), 0.09, fill=GREY, color=GREY)
        words = [r"\textbf{" + str(year) + "}", *lines]
        for k, t in enumerate(words):
            y = y0 + 1.05 + step * (len(words) - 1 - k) if side > 0 else y0 - 1.05 - step * k
            say(c, at, y, t)
