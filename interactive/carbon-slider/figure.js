/* A2, chapter 3: the pattern of a molecule with 1 to 120 carbon atoms, carbon only; see figure.yaml. The still picture is
   figs/A2/a2-03-carbon-slider.py. */
chbFigure("carbon-slider", (function () {
  var W = 400, H = 200, MASS = "#B45309", X0 = 46, X1 = 384, TOP = 34, FOOT = 152;
  function paint(kind, hex, part, mix) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + "%, " + mix + ')"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function Y(h, top) { return FOOT - (FOOT - TOP) * h / top; }
  function bar(x, h, top, wide) {
    return '<rect x="' + (x - wide / 2).toFixed(2) + '" y="' + Y(h, top).toFixed(2) + '" width="' + wide + '" height="' + (FOOT - Y(h, top)).toFixed(2) + '" ' +
      paint("fill", MASS, 82, "var(--ink, #1a1a1a)") + "/>";
  }
  function frame(marks, top, t) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    marks.forEach(function (h) {
      out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(h, top)) + '" y2="' + t.f2(Y(h, top)) + '"/>');
      out.push(text("num", X0 - 6, Y(h, top) + 3.5, h, "end"));
    });
    out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>');
    out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + FOOT + '" y2="' + (TOP - 6) + '"/>');
    return out;
  }
  var RARE = 0.0107;
  function pattern(n) {
    var p = [Math.pow(1 - RARE, n)], j;
    for (j = 1; j <= Math.min(n, 7); j++) p.push(p[j - 1] * (n - j + 1) / j * RARE / (1 - RARE));
    return p;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pattern(v.atoms);
      return { ratio: 100 * p[1] / p[0], none13: 100 * p[0], top: p[1] > p[0] ? 1 : 0, say: v.atoms < 14 ? "small" : (v.atoms < 93 ? "middle" : "large") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = frame([0, 50, 100], 100, t), p = pattern(v.atoms), most = Math.max.apply(null, p);
      p.forEach(function (h, j) {
        var x = X0 + (X1 - X0) * (j + 0.6) / 8.2, high = 100 * h / most;
        out.push(text("num", x, FOOT + 15, j ? "M+" + j : "M"));
        if (high < 0.05) return;
        out.push(bar(x, high, 100, 16));
        out.push(text("num", x, Y(high, 100) - 4, high < 10 ? t.num(high, 1) : t.num(high, 0)));
      });
      out.push(text("lab", 6, 16, vi ? "% của vạch cao nhất" : "% of the tallest bar", "start"));
      out.push(text("lab", (X0 + X1) / 2, FOOT + 34, vi ? "số nguyên tử cacbon nặng trong ion" : "number of heavy carbon atoms in the ion"));
      return out.join("");
    }
  };
})());
