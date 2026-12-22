/* F3, chapter 11: six simulated laboratories with three results each. The random errors are fixed (figs/F3/_f3_11.py has the same
   numbers), and the two sliders stretch them. The colours are those of the chapter, mixed with the ink of the page. */
chbFigure("two-sliders", (function () {
  var W = 400, H = 214, IN = "#4C7391", OUT = "#B3471B", X0 = 40, X1 = 392, Y0 = 186, Y1 = 12, LOW = 70, HIGH = 130;
  var HOUSE = [1.5, -0.6, -1.6, -0.1, -0.3, 1.1];
  var REPEAT = [[0.2, -0.3, 1.0], [-2.3, 0.8, 0.8], [0.3, 1.6, -0.9], [-0.3, 0.0, 1.0], [-0.8, -0.5, -1.1], [-0.7, -0.7, -1.6]];

  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function mean(a) { return a.reduce(function (p, q) { return p + q; }, 0) / a.length; }
  function variance(a) { var m = mean(a); return a.reduce(function (p, q) { return p + (q - m) * (q - m); }, 0) / (a.length - 1); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = HOUSE.map(function (h, i) { return REPEAT[i].map(function (e) { return 100 + v.house * h + v.repeat * e; }); });
      var means = all.map(mean), inside = mean(all.map(variance)), spread = variance(means), between = Math.max(0, spread - inside / 3);
      return { all: all, averages: means, inside: round(Math.sqrt(inside), 100), means: round(Math.sqrt(spread), 100),
        between: round(Math.sqrt(between), 100), say: v.house === 0 ? "equal" : v.house > v.repeat ? "houses" : "repeats" };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      for (k = 70; k <= 130; k += 10) {
        out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>');
        out.push(text("num", X0 - 9, Y(k) + 4, t.num(k, 0), "end"));
      }
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(Y(100)) + '" x2="' + X1 + '" y2="' + t.f2(Y(100)) + '"/>');
      m.all.forEach(function (three, i) {
        var x = X0 + 34 + i * 57;
        out.push('<line x1="' + (x - 16) + '" y1="' + t.f2(Y(m.averages[i])) + '" x2="' + (x + 16) + '" y2="' + t.f2(Y(m.averages[i])) + '" stroke-width="2.6" style="' + ink("stroke", OUT) + '"/>');
        three.forEach(function (r) {
          out.push('<circle cx="' + x + '" cy="' + t.f2(Y(r)) + '" r="4" style="' + ink("fill", IN) + '"/>');
        });
        out.push(text("num", x, Y0 + 20, String.fromCharCode(65 + i)));
      });
      out.push(text("lab", X1, Y1 + 4, vi ? "vạch ngang: trung bình của phòng thí nghiệm" : "level mark: mean of a laboratory", "end"));
      return out.join("");
    },
  };
})());
