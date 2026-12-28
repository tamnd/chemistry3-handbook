/* T4, chapter 6: the hot line of a small plant and the line of the water that becomes steam. The cold line slides sideways. */
chbFigure("cnt-slide-one-line", (function () {
  var W = 440, H = 290, L = 46, R = 424, FOOT = 236, TOP = 44, QMAX = 16, TMAX = 1000, END = 12.37;
  var HOT = [[0, 70], [4.43, 100], [4.43, 200], [6.14, 420], [6.30, 430], [6.40, 434], [6.49, 440], [7.08, 459], [8.42, 516], [9.96, 615], [12.37, 924]];
  var COLD = [[0, 30], [3.072, 250], [8.56, 250]];

  function px(q) { return L + (R - L) * q / QMAX; }
  function py(t) { return FOOT - (FOOT - TOP) * t / TMAX; }
  function on(line, q) {                                                      /* the lower temperature of a line at the heat q */
    var i, a, b;
    for (i = 1; i < line.length; i++) {
      a = line[i - 1]; b = line[i];
      if (q <= b[0] && b[0] > a[0]) return a[1] + (b[1] - a[1]) * (q - a[0]) / (b[0] - a[0]);
    }
    return line[line.length - 1][1];
  }
  function nearest(s) {                                                       /* the lines are straight between their corners, so look there */
    var best = [1e9, 0];
    HOT.map(function (p) { return p[0]; }).concat(COLD.map(function (p) { return p[0] + s; })).forEach(function (q) {
      var d;
      if (q < s || q > END || q > s + 8.56) return;
      d = on(HOT, q) - on(COLD, q - s);
      if (d < best[0]) best = [d, q];
    });
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = nearest(v.s), buy = Math.max(0, v.s + 8.56 - END);
      return { near: n[0], water: v.s, buy: buy, say: n[0] <= 0 ? "cross" : n[0] < 20 ? "close" : v.s < 3.9 ? "best" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = nearest(v.s), y = on(COLD, n[1] - v.s);
      [0, 200, 400, 600, 800, 1000].forEach(function (c) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(c)) + '" x2="' + R + '" y2="' + t.f2(py(c)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(c) + 4) + '" text-anchor="end">' + c + "</text>");
      });
      [0, 4, 8, 12, 16].forEach(function (q) { out.push('<text class="num" x="' + t.f2(px(q)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + q + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      function way(line, s) { return line.map(function (p, i) { return (i ? "L" : "M") + t.f2(px(p[0] + s)) + " " + t.f2(py(p[1])); }).join(""); }
      out.push('<path class="path" d="' + way(HOT, 0) + '"/><path class="line" d="' + way(COLD, v.s) + '"/>');
      out.push('<line class="ref" x1="' + t.f2(px(n[1])) + '" y1="' + (TOP + 60) + '" x2="' + t.f2(px(n[1])) + '" y2="' + FOOT + '"/><circle class="dot" r="5" cx="' + t.f2(px(n[1])) + '" cy="' + t.f2(py(y + m.near / 2)) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt, MW" : "heat, MW") + "</text>");
      out.push('<line class="path" x1="150" y1="16" x2="170" y2="16"/><text class="lab" x="176" y="20" text-anchor="start">' + (vi ? "cần làm nguội" : "must be cooled") + "</text>");
      out.push('<line class="line" x1="300" y1="16" x2="320" y2="16"/><text class="lab" x="326" y="20" text-anchor="start">' + (vi ? "nước thành hơi" : "water to steam") + "</text>");
      return out.join("");
    },
  };
})());
