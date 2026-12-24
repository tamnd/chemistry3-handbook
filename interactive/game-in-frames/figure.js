/* P6, chapter 2: the game with ten players and 30 squares of paper, draw by draw; see figure.yaml. The 380 pairs of digits are
   those of the table in Section 2.7 (a program made them with the starting number 7), so each reader sees the same game. */
chbFigure("game-in-frames", (function () {
  var W = 400, H = 214, FOOT = 168, STEP = 36, LEFT = 24, A = 12, SQUARE = "#BE123C", GAVE = "#1D4ED8";
  var PAIRS = "526018159083016613186091390996030824628194821993518190937865797543231948757491186252760189555979711471049746507529" +
    "170342366712768426846563212233079244026859952890786666176031372159010928159013962459571177774121547280385280841485" +
    "253888539336338750047439575513137353799075116372651676122202972997528820018263304348395486205798682828807290222791" +
    "805888718033401878017598983478878384837261675136134125242731672326865635515058770658948113114402426462889751402614" +
    "014193141705864920831240234483478245040008838737167868433532650201462016849340722470455853043520561748338014126906" +
    "044319829657249208682889093100251678008374071881817414333776174093192544992070741374847771834170471874633191284529" +
    "8415377602077642656515055613044516691564041042346853560688310679247082276544";
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function game(draws) {
    var q = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], idle = 0, i, a, b, moved = false;
    for (i = 0; i < draws; i++) {
      a = +PAIRS.charAt(2 * i); b = +PAIRS.charAt(2 * i + 1);
      moved = a !== b && q[a] > 0;
      if (moved) { q[a]--; q[b]++; } else idle++;
    }
    return { q: q, idle: idle, a: a, b: b, moved: moved };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = game(v.draws), empty = 0, most = 0;
      g.q.forEach(function (s) { if (s === 0) empty++; if (s > most) most = s; });
      return { empty: empty, most: most, idle: g.idle, say: v.draws === 0 ? "start" : v.draws < 100 ? "early" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = game(v.draws), out = [], i, j, x, line;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 10; i++) {
        x = LEFT + STEP * i;
        for (j = 0; j < g.q[i]; j++) {
          out.push('<rect x="' + (x + 6) + '" y="' + (FOOT - 1 - A - 9.4 * j * 1.25).toFixed(1) + '" width="' + A + '" height="' + (A - 2) + '" ' + css("fill", SQUARE, 45) + ' stroke="' + SQUARE + '" stroke-width="0.8"/>');
        }
        out.push(text("num", x + 12, FOOT + 15, i));
      }
      out.push('<line class="axis" x1="' + (LEFT - 4) + '" y1="' + FOOT + '" x2="' + (LEFT + STEP * 10 - 8) + '" y2="' + FOOT + '"/>');
      line = v.draws === 0 ? (vi ? "Mỗi người có ba mảnh" : "Three squares each")
        : g.moved ? (vi ? "Lượt rút " + v.draws + ": người " + g.a + " đưa cho người " + g.b : "Draw " + v.draws + ": player " + g.a + " gives to player " + g.b)
          : (vi ? "Lượt rút " + v.draws + ": " + g.a + " rồi " + g.b + ", không có gì chuyển" : "Draw " + v.draws + ": " + g.a + " and then " + g.b + ", nothing moves");
      out.push(text("lab", LEFT, 14, line, "start"));
      if (g.moved) out.push('<path d="M' + (LEFT + STEP * g.a + 12) + " " + (FOOT + 20) + " V" + (FOOT + 29) + " H" + (LEFT + STEP * g.b + 12) + " V" + (FOOT + 22) + '" fill="none" stroke="' + GAVE + '" stroke-width="1.5"/><circle cx="' + (LEFT + STEP * g.b + 12) + '" cy="' + (FOOT + 22) + '" r="2.5" fill="' + GAVE + '"/>');
      out.push(text("lab", W / 2, H - 4, vi ? "người chơi" : "player"));
      return out.join("");
    }
  };
})());
