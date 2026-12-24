/* F5, chapter 10: the share of the upper of two levels while the temperature rises. On the left the reader sees the place on the curve, on
   the right a hundred molecules on their two levels. The numbers follow from the law; see figure.yaml. The still twin is
   figs/F5/f5-10-warm-the-two-levels.py. */
chbFigure("warm-the-two-levels", (function () {
  var W = 460, H = 268, X0 = 46, X1 = 286, Y0 = 216, Y1 = 40, LOW = "#1D4ED8", UP = "#B45309";
  var RUNS = [[0.25, 0.01825], [0.5, 0.12025], [0.75, 0.21165], [1, 0.2731], [1.5, 0.34035], [2, 0.3778], [2.5, 0.40215], [3, 0.41755], [4, 0.4375], [5, 0.45]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function px(t) { return X0 + (X1 - X0) * t / 5; }
  function py(q) { return Y0 - (Y0 - Y1) * q / 0.55; }
  function crowd(out, n, y, color) {
    for (var i = 0; i < n; i++) out.push("<circle " + ink("fill", color) + ' cx="' + (312 + 9 * (i % 15)) + '" cy="' + (y - 7 - 9 * Math.floor(i / 15)) + '" r="3.4"/>');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = Math.exp(-1 / v.t), q = b / (1 + b);
      return { q: q, climb: b, up: Math.round(100 * q), tries: Math.round(100 * b), say: v.t < 0.35 ? "cold" : v.t > 2.95 ? "hot" : "middle" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", pts = [], k;
      [0, 0.1, 0.2, 0.3, 0.4, 0.5].forEach(function (q) {
        out.push('<line class="ref" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(q).toFixed(1) + '" y2="' + py(q).toFixed(1) + '"/>');
        out.push(text("num", X0 - 6, py(q) + 4, t.num(q, 1), "end"));
      });
      for (k = 5; k <= 500; k += 5) pts.push(px(k / 100).toFixed(1) + "," + py(1 / (1 + Math.exp(100 / k))).toFixed(1));
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", LOW) + ' points="' + pts.join(" ") + '"/>');
      RUNS.forEach(function (r) { out.push("<circle " + ink("fill", LOW) + ' cx="' + px(r[0]).toFixed(1) + '" cy="' + py(r[1]).toFixed(1) + '" r="3.6"/>'); });
      [0, 1, 2, 3, 4, 5].forEach(function (x) { out.push(text("num", px(x), Y0 + 17, x)); });
      out.push(text("lab", (X0 + X1) / 2, H - 14, vi ? "nhiệt độ, kT / khoảng cách" : "temperature, kT / gap"));
      out.push(text("lab", 8, 20, vi ? "phần ở mức trên" : "share on the upper level", "start"));
      out.push('<circle fill="none" stroke-width="3" ' + ink("stroke", UP) + ' cx="' + px(v.t).toFixed(1) + '" cy="' + py(m.q).toFixed(1) + '" r="8"/>');
      crowd(out, m.up, 92, UP);
      crowd(out, 100 - m.up, 206, LOW);
      out.push('<line stroke-width="3" ' + ink("stroke", UP) + ' x1="304" x2="448" y1="92" y2="92"/>');
      out.push('<line stroke-width="3" ' + ink("stroke", LOW) + ' x1="304" x2="448" y1="206" y2="206"/>');
      out.push(text("lab", 376, 110, (vi ? "mức trên: " : "upper level: ") + m.up));
      out.push(text("lab", 376, 224, (vi ? "mức dưới: " : "lower level: ") + (100 - m.up)));
      return out.join("");
    },
  };
})());
