/* P3, chapter 6: a vessel in a bath or in a thick coat, with a piston or with a lid that is screwed down. The two choices fix what is held and what falls or rises.
   See figure.yaml. */
chbFigure("which-energy", (function () {
  var W = 400, H = 225, STEEL = "#334155", WATER = "#0E7490", HEAT = "#BE123C", FREE = "#0F766E", SUM = "#7E22CE", COAT = "#CA8A04";
  var WORDS = { en: ["held", "falls", "rises", "bath", "coat"], vi: ["gi\u1eef c\u1ed1 \u0111\u1ecbnh", "gi\u1ea3m", "t\u0103ng", "b\u1ec3", "l\u1edbp c\u00e1ch nhi\u1ec7t"] };
  var CASES = { uv: ["U, V", "S"], hp: ["H, p", "S"], tv: ["T, V", "A"], tp: ["T, p", "G"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { say: v.heat ? (v.wall ? "tp" : "tv") : v.wall ? "hp" : "uv" }; },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], c = CASES[m.say], top = v.wall ? 95 : 62, k;
      function rect(x, y, a, b, col, part, line) { o.push('<rect x="' + x + '" y="' + y + '" width="' + a + '" height="' + b + '" stroke-width="' + (line || 1.2) + '" style="' + ink("fill", col, part) + ";" + ink("stroke", col) + '"/>'); }
      function text(x, y, a, size, col) { o.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle" style="font-size:' + size + "px" + (col ? ";" + ink("fill", col) : "") + '">' + a + "</text>"); }
      function arrow(x, y, dx, dy, col) {
        var n = Math.hypot(dx, dy), a = dx / n, b = dy / n, ex = x + dx, ey = y + dy;
        o.push('<line x1="' + x + '" y1="' + y + '" x2="' + (ex - 6 * a) + '" y2="' + (ey - 6 * b) + '" stroke-width="2.4" style="' + ink("stroke", col) + '"/>');
        o.push('<path d="M' + ex + " " + ey + "L" + (ex - 9 * a - 5 * b) + " " + (ey - 9 * b + 5 * a) + "L" + (ex - 9 * a + 5 * b) + " " + (ey - 9 * b - 5 * a) + 'Z" style="' + ink("fill", col) + '"/>');
      }
      if (v.heat) rect(22, 70, 176, 130, WATER, 22); else rect(46, 50, 128, 150, COAT, 30);
      text(110, 217, v.heat ? w[3] : w[4], 12);
      rect(65, 40, 90, 140, STEEL, 4, 2.6);
      rect(66.5, top + 12, 87, 166.5 - top, WATER, 45, 0.6);
      if (v.wall) {
        rect(66.5, top, 87, 12, STEEL, 45);
        arrow(110, 70, 0, -26, STEEL); arrow(110, 64, 0, 26, STEEL);
      } else {
        rect(54, 46, 112, 16, STEEL, 45);
        for (k = 0; k < 2; k++) o.push('<circle cx="' + (60 + 100 * k) + '" cy="54" r="3.4" stroke-width="1" style="' + ink("fill", STEEL, 10) + ";" + ink("stroke", STEEL) + '"/>');
      }
      if (v.heat) { arrow(64, 140, -30, 0, HEAT); arrow(40, 140, 40, 0, HEAT); arrow(156, 140, 30, 0, HEAT); arrow(180, 140, -40, 0, HEAT); }
      text(300, 60, w[0], 13); text(300, 90, c[0], 24, STEEL);
      text(300, 136, v.heat ? w[1] : w[2], 13); text(292, 176, c[1], 36, v.heat ? FREE : SUM);
      arrow(328, v.heat ? 148 : 178, 0, v.heat ? 30 : -30, v.heat ? FREE : SUM);
      return o.join("");
    },
  };
})());
