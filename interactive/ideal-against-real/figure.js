/* P1, chapter 13: carbon dioxide at 300 K. The dashed line is pV = RT, the line is the equation of van der Waals with the two
   constants of the sliders, and the points are five measured values (NIST WebBook, as in figs/P1/_p1_13_real.py). Each point
   has a thin line to the curve, its miss. The accent is the curve that the reader makes. */
chbFigure("ideal-against-real", (function () {
  var RT = 0.0831446261815324 * 300, POINTS = [[1.11643, 20], [0.694429, 30], [0.47855, 40], [0.34276, 50], [0.2414, 60]];
  var W = 400, H = 220, X0 = 34, X1 = 376, Y0 = 188, Y1 = 22, VM = 1.2, PM = 110;
  function f2(x) { return Math.round(100 * x) / 100; }
  function px(v) { return f2(X0 + (X1 - X0) * v / VM); }
  function py(p) { return f2(Y0 - (Y0 - Y1) * p / PM); }
  function press(v, a, b) { return RT / (v - b) - a / (v * v); }
  function text(c, x, y, s, at) { return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (at || "middle") + '">' + s + "</text>"; }
  function line(fn, from) {
    var d = "", v, p, on = false;
    for (v = from; v <= VM + 1e-9; v += 0.005) {
      p = fn(v);
      if (p > PM || p < 0) { on = false; continue; }
      d += (on ? " L" : " M") + px(v) + "," + py(p);
      on = true;
    }
    return d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var worst = 0;
      POINTS.forEach(function (q) { var m = press(q[0], v.a, v.b) - q[1]; if (Math.abs(m) > Math.abs(worst)) worst = m; });
      return { p40: press(0.47855, v.a, v.b), worst: worst,
        say: Math.abs(worst) < 1 ? "fit" : v.a === 0 && v.b === 0 ? "law" : worst > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 20, 40, 60, 80, 100].forEach(function (p) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + py(p) + '" x2="' + X0 + '" y2="' + py(p) + '"/>');
        out.push(text("num", X0 - 7, py(p) + 4, t.num(p, 0), "end"));
      });
      [0, 0.4, 0.8, 1.2].forEach(function (u) {
        out.push('<line class="tick" x1="' + px(u) + '" y1="' + Y0 + '" x2="' + px(u) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", px(u), Y0 + 17, t.num(u, 1)));
      });
      out.push(text("lab", X0 + 8, 17, "bar", "start"));
      out.push(text("lab", px(1), Y0 + 17, "L/mol"));
      out.push('<path class="ref" fill="none" stroke-dasharray="5 4" d="' + line(function (u) { return RT / u; }, 0.21) + '"/>');
      out.push('<path class="path" fill="none" d="' + line(function (u) { return press(u, v.a, v.b); }, 0.19) + '"/>');
      POINTS.forEach(function (q) {
        var p = Math.max(0, Math.min(PM, press(q[0], v.a, v.b)));
        out.push('<line class="tick" x1="' + px(q[0]) + '" y1="' + py(q[1]) + '" x2="' + px(q[0]) + '" y2="' + py(p) + '"/>');
        out.push('<circle fill="currentColor" cx="' + px(q[0]) + '" cy="' + py(q[1]) + '" r="3.6"/>');
      });
      out.push(text("lab", px(0.72), py(88), vi ? "nét đứt: định luật đơn giản" : "dashed: the simple law", "start"));
      out.push(text("lab", px(0.72), py(78), vi ? "chấm: đo được" : "points: measured", "start"));
      return out.join("");
    },
  };
})());
