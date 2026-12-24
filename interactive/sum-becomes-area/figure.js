/* P6, chapter 4: the sum of e^(-a j^2) over j = 1, 2, 3 ... as bars, and the area under the curve; see figure.yaml. The bar j
   goes from j - 1 to j. The colour is that of figs/P6/_p6.py. */
chbFigure("sum-becomes-area", (function () {
  var W = 400, H = 230, LEFT = 40, RIGHT = 384, TOP = 34, FOOT = 178, FACTOR = "#0F6868";
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = 0, j, area = 0.5 * Math.sqrt(Math.PI / v.a);
      for (j = 1; j * j * v.a < 60; j++) s += Math.exp(-v.a * j * j);
      return { sum: s, area: area, missing: 100 * (1 - s / area), say: v.a > 0.5 ? "coarse" : v.a > 0.03 ? "middle" : "fine" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", last = Math.ceil(3 / Math.sqrt(v.a)), out = [], path = [], j, i, x, step;
      function X(q) { return LEFT + (RIGHT - LEFT) * q / last; }
      function Y(q) { return FOOT - (FOOT - TOP) * q; }
      function n(s) { return vi ? String(s).replace(".", ",") : String(s); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (j = 1; j <= last; j++) {
        x = Math.exp(-v.a * j * j);
        out.push('<rect x="' + t.f2(X(j - 1)) + '" y="' + t.f2(Y(x)) + '" width="' + t.f2(X(j) - X(j - 1)) + '" height="' + t.f2(FOOT - Y(x)) +
          '" fill="' + FACTOR + '" fill-opacity="0.3" stroke="' + FACTOR + '" stroke-width="0.8"/>');
      }
      for (i = 0; i <= 120; i++) { x = last * i / 120; path.push((i ? "L" : "M") + t.f2(X(x)) + " " + t.f2(Y(Math.exp(-v.a * x * x)))); }
      out.push('<path d="' + path.join("") + '" fill="none" stroke="' + FACTOR + '" stroke-width="2.2"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + (TOP - 8) + '" x2="' + LEFT + '" y2="' + FOOT + '"/>');
      [0, 0.5, 1].forEach(function (q) { out.push(text("num", LEFT - 6, Y(q) + 4, n(q), "end")); });
      step = last <= 6 ? 1 : last <= 12 ? 2 : last <= 20 ? 5 : 10;
      for (j = 0; j <= last; j += step) out.push(text("num", X(j), FOOT + 16, j));
      out.push(text("lab", (LEFT + RIGHT) / 2, FOOT + 36, vi ? "số thứ tự j" : "number j"));
      out.push(text("lab", RIGHT, TOP, "a = " + n(v.a.toFixed(2)), "end"));
      return out.join("");
    }
  };
})());
