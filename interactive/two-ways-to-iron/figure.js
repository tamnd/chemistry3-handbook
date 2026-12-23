/* S15, chapter 8: two gases take the oxygen out of iron ore. The numbers are in figure.yaml.
   The still twin is figs/S15/s15-08-two-ways-to-iron.py. */
chbFigure("two-ways-to-iron", (function () {
  var W = 440, H = 250, FE = 55.845, O = 15.999, C = 12.011, HY = 1.008, MARK = "#0F6868";
  var LOOK = { Fe: ["#B7704A", 15], O: ["#DC4A3D", 12], C: ["#6B7280", 12], H: ["#F3F4F6", 9] };

  function ball(s, x, y) {
    var a = LOOK[s];
    return '<circle cx="' + x + '" cy="' + y + '" r="' + a[1] + '" fill="' + a[0] + '" stroke="#1a1a1a" stroke-width="1"/><text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="11" fill="'
      + (s === "H" ? "#1a1a1a" : "#ffffff") + '">' + s + "</text>";
  }
  function text(x, y, s) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function gas(way, x, y, full) {        // one molecule, with or without the atom of oxygen that it takes
    if (way === 1) return ball("O", x - 20, y) + (full ? ball("O", x + 20, y) : "") + ball("C", x, y);
    return full ? ball("H", x - 13, y + 10) + ball("H", x + 13, y + 10) + ball("O", x, y) : ball("H", x - 8, y) + ball("H", x + 8, y);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var helper = v.way === 1 ? C + O : 2 * HY;
      return { gas: v.k * (helper + O), ae: 100 * 2 * FE / (2 * FE + 3 * O + 3 * helper), say: v.k === 0 ? "begin" : v.k < 3 ? "some" : v.way === 1 ? "carbon" : "water" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, X = [22, 82, 142], free = v.k === 3;
      var name = v.way === 1 ? ["CO", "CO\u2082"] : ["H\u2082", "H\u2082O"];
      out.push(text(82, 24, free ? (vi ? "kim loại: 2 Fe" : "the metal: 2 Fe") : vi ? "quặng" : "the ore"));
      out.push('<rect class="axis" fill="none" x="8" y="36" width="150" height="82" rx="8"' + (free ? ' stroke-width="2.4"' : "") + "/>");
      for (k = 0; k < 3; k++) if (k >= v.k) out.push(ball("O", X[k] + 1, 88));
      out.push(ball("Fe", 54, 70) + ball("Fe", 112, 70));
      out.push(text(82, 158, (vi ? "còn chờ: " : "still waiting: ") + (3 - v.k) + " " + name[0]));
      for (k = 0; k < 3; k++) if (k >= v.k) out.push(gas(v.way, 32 + 52 * k + (v.way === 1 ? 6 : 0), 195, 0));
      out.push('<line stroke="' + MARK + '" stroke-width="2.4" x1="176" y1="125" x2="216" y2="125"/><path fill="' + MARK + '" d="M226 125 l-11 -6 v12 Z"/>');
      out.push(text(335, 24, (vi ? "khí mới: " : "the new gas: ") + v.k + " " + name[1]));
      out.push('<rect class="axis" fill="none" x="240" y="36" width="190" height="196" rx="8"/>');
      for (k = 0; k < v.k; k++) out.push(gas(v.way, 335, 70 + 60 * k, 1));
      return out.join("");
    },
  };
})());
