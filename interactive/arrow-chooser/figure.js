/* F4, chapter 7: eight lines, and six signs to put in the gap. The same lines as in figs/F4/f4-07-arrow-chooser.py. */
chbFigure("arrow-chooser", (function () {
  var W = 420, H = 172, Y = 62, MID = 210;
  var GOOD = [1, 2, 3, 4, 5, 6, 1, 1];
  var LINES = [["CH₄ + 2O₂", "CO₂ + 2H₂O"], ["CH₃COOH + H₂O", "CH₃COO⁻ + H₃O⁺"], null, ["H₃N :", "H⁺"], ["Cl :", "Cl"],
    ["CH₃COOC₂H₅", "CH₃COOH + C₂H₅OH"], ["Cl", "H"], ["H₃N", "Pt²⁺"]];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var line = Math.round(v.claim), sign = Math.round(v.arrow);
      return { fits: GOOD.filter(function (g) { return g === sign; }).length, say: (GOOD[line - 1] === sign ? "r" : "w") + line };
    },
    draw: function (v, m, t) {
      var line = Math.round(v.claim), sign = Math.round(v.arrow), good = m.say.charAt(0) === "r";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, anchor, size) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:' + size + 'px" text-anchor="' + anchor + '">' + s + "</text>");
      }
      function path(d, name) { out.push('<path class="' + name + '" fill="none" d="' + d + '"/>'); }
      function p(x, y) { return t.f2(x) + " " + t.f2(y); }
      // The sign k with its middle at (x, y), 44 wide.
      function draw(k, x, y, name) {
        var a = x - 22, b = x + 22, d = "";
        if (k === 1 || k === 3) {
          d = "M" + p(a, y) + " L" + p(b, y) + " M" + p(b - 7, y - 4) + " L" + p(b, y) + " L" + p(b - 7, y + 4);
          if (k === 3) d += " M" + p(a + 7, y - 4) + " L" + p(a, y) + " L" + p(a + 7, y + 4);
        } else if (k === 2) {
          d = "M" + p(a, y - 2.5) + " L" + p(b, y - 2.5) + " L" + p(b - 8, y - 7) + " M" + p(b, y + 2.5) + " L" + p(a, y + 2.5) + " L" + p(a + 8, y + 7);
        } else if (k === 6) {
          d = "M" + p(a, y - 3) + " L" + p(b - 5, y - 3) + " M" + p(a, y + 3) + " L" + p(b - 5, y + 3) + " M" + p(b - 10, y - 8) + " L" + p(b, y) + " L" + p(b - 10, y + 8);
        } else {
          d = "M" + p(a, y + 5) + " Q" + p(x, y - 21) + " " + p(b, y + 5) + " L" + p(b - 8.5, y + 0.5);
          if (k === 4) d += " M" + p(b, y + 5) + " L" + p(b - 1, y - 4.5);
        }
        path(d, name);
      }
      // The acetate ion; up is 1 when the upper oxygen atom has the two lines.
      function ion(x, up) {
        var c = [x, Y - 2];
        path("M" + p(c[0] - 27, c[1]) + " L" + p(c[0], c[1]), "line");
        [1, -1].forEach(function (s) {
          var two = s === up, e = [c[0] + 14, c[1] - 23 * s];
          (two ? [-2.4, 2.4] : [0]).forEach(function (w) {
            path("M" + p(c[0] + w * 0.87, c[1] + w * 0.5 * s) + " L" + p(e[0] + w * 0.87, e[1] + w * 0.5 * s), "line");
          });
          text(c[0] + 21, c[1] - 34 * s + 5, two ? "O" : "O⁻", "middle", 15);
        });
        text(c[0] - 30, c[1] + 5, "CH₃", "end", 15);
      }
      text(8, 18, String(line), "start", 15);
      if (LINES[line - 1]) {
        text(MID - 34, Y + 5, LINES[line - 1][0], "end", 15);
        text(MID + 34, Y + 5, LINES[line - 1][1], "start", 15);
      } else {
        ion(MID - 70, 1); ion(MID + 100, -1);
      }
      draw(sign, MID, Y, good ? "path a" : "path");
      for (var k = 1; k <= 6; k++) {
        var x = 35 + 70 * (k - 1);
        if (k === sign) out.push('<rect class="fill-soft" x="' + (x - 31) + '" y="121" width="62" height="46" rx="5"/>');
        draw(k, x, 134, k === sign ? "path" : "muted");
        text(x, 161, String(k), "middle", 11);
      }
      return out.join("");
    },
  };
})());
