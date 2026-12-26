"""F6, front matter, fig:f6-long-strip-6. From 1900 to 1945, with the words and the dates of the chapters."""

from _f6_00 import FULL, H, draw, figure

EUROPE = [
    (1902, "1902", "Marie Curie: radium has a weight", 11),
    (1904, "1904", "nineteen women ask to be fellows", 14),
    (1909, "1909", "Haber's apparatus makes ammonia", 12),
    (1913, "1913", "Oppau works; Moseley counts", 12),
    (1915, "22 April 1915", "chlorine at Ypres", 12),
    (1920, "1920", "Staudinger: very long molecules", 13),
    (1920.1, "1920", "21 women are fellows in London", 14),
    (1925, "17 June 1925", "Geneva forbids gas in war", 12),
    (1929, "1929", "Lonsdale sees a flat ring", 8),
    (1939, "January 1939", "the nucleus of uranium splits", 11),
    (1939.1, "1939", "Marguerite Perey fills place 87", 9),
    (1940, "25 May 1940", "eight mice and penicillin, Oxford", 13),
]
OTHERS = [
    (1902, "1902", "Ray's history of chemistry in India", 2),
    (1908, "1908", "Kikunae Ikeda, Tokyo, finds a taste", 13),
    (1911.5, "1912", "a book on the rubber of the Putumayo and the dead", 13),
    (1911, "1911", "Umetaro Suzuki looks into rice bran", 13),
    (1913, "21 August 1913", "Sendai: three women may study", 14),
    (1914, "1914", "Harvard: lead with two weights", 11),
    (1915, "1915", "Alice Ball, Honolulu, helps the sick", 13),
    (1916, "1916", "Lewis: two electrons make a bond", 11),
    (1930, "April 1930", "Julian Hill pulls a thread", 13),
    (1935, "28 February 1935", "nylon, Wilmington", 13),
]


@figure("f6-00-long-strip-6", size=(FULL, H), aspect="auto", kind="story",
        alt=("A time line that runs down, from 1900 to 1945, with Europe on the left and other places on the right. Left: 1902, 1904, "
             "1909, 1913, 22 April 1915, 1920, 1920, 17 June 1925, 1929, January 1939, 1939, 25 May 1940. Right: 1902, 1908, 1912, "
             "1911, 21 August 1913, 1914, 1915, 1916, April 1930, 28 February 1935."))
def strip(c):
    draw(c, 1900, 1945, (1900, 1905, 1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945), EUROPE, OTHERS)
