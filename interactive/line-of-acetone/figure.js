/* P9, chapter 6: a line that the reader moves through thirteen measured points; see figure.yaml. */
chbFigure("line-of-acetone", (function () {
  var W = 480, H = 330, X0 = 52, X1 = 466, Y0 = 280, Y1 = 34, LINE = "#BE185D", AXIS = "#475569";
  // helium in 1e18 per cm3, value, error
  var DATA = [[0.0331, 0.36309, 0.0229], [0.104, 0.3537, 0.0203], [0.163, 0.3629, 0.0211], [0.332, 0.3757, 0.0186], [0.652, 0.39186, 0.011], [0.971, 0.40773, 0.0117], [1.66, 0.53296, 0.0155], [2.48, 0.5639, 0.0134], [3.3, 0.5958, 0.0162], [4.16, 0.63498, 0.0169], [4.99, 0.7648, 0.02], [6.65, 0.8884, 0.0298], [8.24, 1.048, 0.027]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function px(u) { return X0 + (X1 - X0) * u / 9; }
  function py(v) { return Y0 - (Y0 - Y1) * v / 1.4; }
  function seg(a, b, c, d, hex, wide) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + ink("stroke", hex) + ";stroke-width:" + wide + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var chi = 0, hits = 0;
      DATA.forEach(function (p) {
        var d = p[1] - v.height - v.rise * p[0];
        chi += d * d / (p[2] * p[2]) / 11;
        if (Math.abs(d) <= p[2]) hits += 1;
      });
      return { chi: chi, hits: hits, slope: v.rise / v.height * 602.214076, say: chi <= 3 ? "best" : chi <= 12 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 0; k <= 9; k += 1) out += seg(px(k), Y0, px(k), Y0 + 5, AXIS, 1) + word(px(k), Y0 + 20, String(k), "middle");
      for (k = 0; k <= 7; k += 1) out += '<g style="opacity:' + (k ? 0.25 : 1) + '">' + seg(X0, py(k / 5), X1, py(k / 5), AXIS, 1) + "</g>" + word(X0 - 7, py(k / 5) + 5, t.num(k / 5, 1), "end");
      out += seg(X0, Y0, X0, Y1, AXIS, 1) + word((X0 + X1) / 2, Y0 + 42, vi ? "heli, t\u1ec9 t\u1ec9 nguy\u00ean t\u1eed trong 1 cm\u00b3" : "helium, billion billion atoms in 1 cm\u00b3", "middle") + word(6, 20, vi ? "gi\u00e1 tr\u1ecb \u1edf 302 nm" : "value at 302 nm", "start");
      k = Math.min(9, (1.4 - v.height) / v.rise);
      out += seg(px(0), py(v.height), px(k), py(v.height + k * v.rise), LINE, 1.6);
      DATA.forEach(function (p) {
        var hit = Math.abs(p[1] - v.height - v.rise * p[0]) <= p[2];
        out += seg(px(p[0]), py(p[1] - p[2]), px(p[0]), py(p[1] + p[2]), AXIS, 1.2) + seg(px(p[0]) - 3, py(p[1] - p[2]), px(p[0]) + 3, py(p[1] - p[2]), AXIS, 1.2) + seg(px(p[0]) - 3, py(p[1] + p[2]), px(p[0]) + 3, py(p[1] + p[2]), AXIS, 1.2) + '<circle cx="' + t.f2(px(p[0])) + '" cy="' + t.f2(py(p[1])) + '" r="2.4" style="stroke-width:1.2;' + ink("stroke", AXIS) + ";" + (hit ? ink("fill", AXIS) : "fill:var(--bg, #fff)") + '"/>';
      });
      return out + word(px(0.3), py(1.27), vi ? "ch\u1ea5m \u0111\u1ea7y: \u0111\u01b0\u1eddng th\u1eb3ng ch\u1ea1m thanh sai s\u1ed1" : "full dot: the line touches its bar", "start");
    },
  };
})());
