/* A2, chapter 2: four ions of nominal mass 44 with hills of equal height. A larger resolving power makes each hill narrower. The still twin
   is figs/A2/a2-02-four-under-the-lens.py. */
chbFigure("resolve-slider", (function () {
  var IONS = [[43.989281, "CO₂"], [44.000514, "N₂O"], [44.025666, "C₂H₄O"], [44.062051, "C₃H₈"]];
  var A = 43.95, B = 44.10, X0 = 30, X1 = 510, FOOT = 220, TOP = 24, N = 960, MASS = "#B45309", GREY = "#6B7280", INK = "#1a1a1a";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function px(m) { return X0 + (X1 - X0) * (m - A) / (B - A); }
  function line(x, y, x2, y2, hex, wide, more) {
    return "<line " + (more || "") + ' x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + "/>";
  }
  function text(x, y, words, hex, side) {
    return '<text class="lab" font-size="12" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" ' + ink("fill", hex) + ">" + words + "</text>";
  }
  function curve(power) {                                    // the sum of the four hills at N + 1 places
    var out = [], k, m;
    for (k = 0; k <= N; k++) {
      m = A + (B - A) * k / N;
      out.push(IONS.reduce(function (s, p) { var d = (m - p[0]) * power / p[0]; return s + Math.exp(-4 * Math.LN2 * d * d); }, 0));
    }
    return out;
  }

  return {
    view: "0 0 540 290",
    model: function (v) {
      var y = curve(v.power), n = 0, k;
      for (k = 1; k < N; k++) if (y[k] > y[k - 1] && y[k] >= y[k + 1] && y[k] > 0.01) n++;
      return { width: 44 / v.power, n: n, say: ["one", "one", "two", "three", "four"][n] };
    },
    draw: function (v, model, t) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], y = curve(v.power), most = Math.max.apply(null, y), d = [], k;
      for (k = 0; k <= N; k++) d.push((X0 + (X1 - X0) * k / N).toFixed(1) + " " + (FOOT - (FOOT - TOP) * y[k] / most).toFixed(1));
      out.push('<path d="M' + X0 + " " + FOOT + "L" + d.join("L") + "L" + X1 + " " + FOOT + 'Z" stroke="none" fill-opacity="0.16" ' + ink("fill", MASS) + "/>");
      out.push('<path d="M' + d.join("L") + '" fill="none" stroke-width="2.2" ' + ink("stroke", MASS) + "/>");
      out.push(line(X0, FOOT, X1, FOOT, INK, 1.2));
      for (k = 0; k < 4; k++) {
        var m = 43.96 + 0.04 * k;
        out.push(line(px(m), FOOT, px(m), FOOT + 5, INK, 1.2), text(px(m), FOOT + 19, t.num(m, 2), INK, "middle"));
      }
      // the true places of the four ions, below the numbers
      IONS.forEach(function (p, i) {
        out.push(line(px(p[0]), FOOT + 28, px(p[0]), FOOT + 42, GREY, 2));
        out.push(text(px(p[0]) + [-6, 6, 0, 0][i], FOOT + 57, p[1], INK, "middle"));
      });
      return out.join("");
    }
  };
})());
