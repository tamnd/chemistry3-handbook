/* P3, chapter 10: the 16 rows of Zawidzki (1900), Table 39, chloroform and acetone at 35.17 °C. The reader chooses a row, and two
   ratios of heights give the activity and the coefficient of chloroform. The paper prints 0.2630 in row 4; the mean of its own two
   measurements is 0.2680. The still twin is figs/P3/p3-10-activity-from-vapour.py. */
chbFigure("activity-from-vapour", (function () {
  var ROWS = [[0.0595, 9.3], [0.1217, 20.1], [0.1835, 31.8], [0.268, 50.4], [0.2897, 55.1], [0.3613, 72.6], [0.4008, 84.3], [0.424, 89.4],
    [0.4934, 111.6], [0.5083, 115.3], [0.5135, 117.4], [0.5523, 130.5], [0.5812, 139.9], [0.6622, 169.9], [0.8022, 224.3], [0.9177, 266.3]];
  var PURE = 293.1, W = 400, H = 262, X0 = 42, X1 = 300, Y0 = 226, Y1 = 22, PM = 300, BROWN = "#B45309", GREY = "#6B7280", INK = "#1a1a1a";
  function f1(q) { return q.toFixed(1); }
  function px(x) { return X0 + (X1 - X0) * x; }
  function py(p) { return Y0 - (Y0 - Y1) * p / PM; }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function bar(x, p, hex, width) {
    return '<line stroke-width="' + width + '" x1="' + f1(x) + '" y1="' + Y0 + '" x2="' + f1(x) + '" y2="' + f1(py(p)) + '" ' + ink("stroke", hex) + "/>" +
      '<line stroke-width="' + width + '" x1="' + f1(x - 5) + '" y1="' + f1(py(p)) + '" x2="' + f1(x + 5) + '" y2="' + f1(py(p)) + '" ' + ink("stroke", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = ROWS[v.row - 1], line = PURE * r[0];
      return { x: r[0], p: r[1], line: line, a: r[1] / PURE, g: r[1] / line, say: r[0] < 0.2 ? "rare" : r[0] > 0.8 ? "crowd" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 100, 200, 300].forEach(function (p) { out.push(text("num", X0 - 6, py(p) + 4, t.num(p, 0), "end")); });
      [0, 0.5, 1].forEach(function (x) { out.push(text("num", px(x), Y0 + 16, t.num(x, x === 0.5 ? 1 : 0))); });
      out.push(text("lab", X0 + 6, 14, vi ? "áp suất, mmHg" : "pressure, mmHg", "start"));
      out.push(text("lab", px(0.5), Y0 + 32, vi ? "phần mol của chloroform" : "mole fraction of chloroform"));
      out.push('<line stroke-width="1.2" stroke-dasharray="6 4" x1="' + px(0) + '" y1="' + Y0 + '" x2="' + px(1) + '" y2="' + f1(py(PURE)) + '" ' + ink("stroke", GREY) + "/>");
      ROWS.forEach(function (r) { out.push('<circle cx="' + f1(px(r[0])) + '" cy="' + f1(py(r[1])) + '" r="2.6" ' + ink("fill", BROWN) + "/>"); });
      out.push(bar(px(m.x) + 4, m.line, INK, 1.4), bar(px(m.x) - 4, m.p, BROWN, 3), bar(px(1), PURE, INK, 1.4));
      out.push('<circle cx="' + f1(px(m.x)) + '" cy="' + f1(py(m.p)) + '" r="5" ' + ink("fill", BROWN) + "/>");
      if (v.row > 3) out.push(text("num", px(m.x) - 11, py(m.p / 2) + 4, "1", "end", BROWN));
      else out.push(text("num", px(m.x) - 4, py(m.p) - 10, "1", "middle", BROWN));
      out.push(text("num", px(m.x) + 11, py(m.line / 2) + 4, "2", "start"), text("num", px(1) + 9, py(PURE / 2) + 4, "3", "start"));
      out.push(text("lab", 322, 40, vi ? "1 chia 3:" : "1 over 3:", "start"), text("lab", 322, 56, "a = " + t.num(m.a, 3), "start", BROWN));
      out.push(text("lab", 322, 84, vi ? "1 chia 2:" : "1 over 2:", "start"), text("lab", 322, 100, "γ = " + t.num(m.g, 2), "start", BROWN));
      return out.join("");
    },
  };
})());
