/* P8, chapter 4: the film pressure of palmitic acid on water, and 96 molecules from above behind a wall. See figure.yaml. */
chbFigure("lyr-push-the-barrier", (function () {
  var COLD = "#0B4F8A", WARM = "#C2410C", LEAF = "#15803D", GREY = "#6B7280", END = 'text-anchor="end"', MID = 'text-anchor="middle"';
  var C = {
    16: [[0.22, 0], [0.214, 1.1], [0.209, 2.2], [0.206, 3.4], [0.204, 5.6], [0.195, 11], [0.19, 16.3], [0.186, 21.7], [0.1815, 26.9], [0.175, 32.6], [0.1695, 37.8], [0.163, 43.5], [0.154, 48.6], [0.149, 54], [0.145, 56], [0.138, 58.3], [0.134, 60.6], [0.1115, 62.7], [0.0755, 63.6], [0.036, 64]],
    45: [[0.34, 0], [0.3285, 1.1], [0.308, 3.3], [0.276, 5.6], [0.23, 8.5], [0.2025, 10.8], [0.186, 12.8], [0.154, 15.2], [0.13, 16.9], [0.111, 18.9], [0.108, 21.3], [0.098, 26.6], [0.094, 31.9], [0.086, 37.3], [0.0815, 42.6], [0.074, 48], [0.0695, 53.5], [0.041, 58.6], [0.034, 60], [0.017, 62.2]]
  };
  var FULL = {16: 0.145, 45: 0.2}, NM = 23, X0 = 280, Y0 = 62, HIGH = 5, ALL = 96;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function X(a) { return 36 + 520 * a; }
  function Y(p) { return 205 - 2.4 * p; }
  function pressure(q, a) {
    if (a >= q[0][0]) { return 0; }
    for (var k = 1; k < q.length; k++) { if (a >= q[k][0]) { return q[k - 1][1] + (q[k][1] - q[k - 1][1]) * (q[k - 1][0] - a) / (q[k - 1][0] - q[k][0]); } }
    return q[q.length - 1][1];
  }
  function chance(i, k) { var s = Math.sin(12.9898 * i + 78.233 * k) * 43758.5453; return s - Math.floor(s) - 0.5; }
  function curve(q, hex, hollow) {
    return '<polyline points="' + q.map(function (r) { return f1(X(r[0])) + "," + f1(Y(r[1])); }).join(" ") + '" fill="none" stroke-width="1.6" style="' + ink("stroke", hex) + '"/>' +
      q.slice(1).map(function (r) { return '<circle cx="' + f1(X(r[0])) + '" cy="' + f1(Y(r[1])) + '" r="2.6" stroke-width="1.2" style="' + ink("stroke", hex) + ";" + (hollow ? "fill:var(--paper, #fff)" : ink("fill", hex)) + '"/>'; }).join("");
  }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var t = v.t < 30 ? 16 : 45, a = v.a;
      return { p: pressure(C[t], a), h: 0.45 / a, n: Math.min(ALL, ALL * a / FULL[t]), t: t, say: t === 16 ? (a > 0.2175 ? "islands" : a > 0.1475 ? "solid" : "broken") : (a > 0.3375 ? "open" : a > 0.1975 ? "liquid" : "leaking") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", hex = m.t === 16 ? COLD : WARM, long = ALL * v.a / HIGH, out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', wall = X0 + long * NM, i, j, x, y, s;
      [0, 20, 40, 60].forEach(function (g) { out += '<line class="grid" x1="36" y1="' + Y(g) + '" x2="248" y2="' + Y(g) + '"/>' + text(31, Y(g) + 4, t.num(g, 0), END); });
      [0.1, 0.2, 0.3, 0.4].forEach(function (g) { out += '<line class="axis" x1="' + X(g) + '" y1="205" x2="' + X(g) + '" y2="209"/>' + text(X(g), 222, t.num(g, 1), MID); });
      out += '<line class="axis" x1="36" y1="205" x2="248" y2="205"/><line class="axis" x1="36" y1="205" x2="36" y2="30"/>' + curve(C[16], COLD, false) + curve(C[45], WARM, true) +
        text(X(0.185), Y(47), "16 °C", "", COLD) + text(X(0.26), Y(14), "45 °C", "", WARM) +
        '<circle cx="' + f1(X(v.a)) + '" cy="' + f1(Y(m.p)) + '" r="7" fill="none" stroke-width="2.2" style="' + ink("stroke", hex) + '"/>' +
        text(8, 16, vi ? "áp suất màng, mN/m" : "film pressure, mN/m") + text(248, 240, vi ? "diện tích cho mỗi phân tử, nm²" : "area for each molecule, nm²", END);
      // the water behind the wall, and the molecules on it
      s = (m.say === "islands" ? 0.214 : Math.max(v.a, FULL[m.t])) * ALL / HIGH / 8;
      out += '<rect x="' + X0 + '" y="' + Y0 + '" width="' + f1(long * NM) + '" height="' + HIGH * NM + '" style="fill:color-mix(in srgb, #0B4F8A 16%, var(--paper, #fff))"/>';
      for (j = 0; j < 12; j++) {
        for (i = 0; i < 8; i++) {
          x = (i + 0.25 + 0.5 * (j % 2)) * s; y = (j + 0.5) * HIGH / 12;
          if (m.t === 45) { x += 0.9 * (s - 0.42) * chance(8 * j + i, 1); y += 0.12 * chance(8 * j + i, 2); }
          if (x > long - 0.1) { continue; }
          out += '<circle cx="' + f1(X0 + x * NM) + '" cy="' + f1(Y0 + y * NM) + '" r="4.4" stroke-width="0.8" style="' + ink("stroke", LEAF) + ';fill:color-mix(in srgb, #15803D 42%, var(--paper, #fff))"/>';
        }
      }
      out += '<rect x="' + f1(wall + 1) + '" y="' + (Y0 - 5) + '" width="4" height="' + (HIGH * NM + 10) + '" style="' + ink("fill", GREY) + '"/>';
      out += text(X0, 32, (vi ? "nhìn từ trên, " : "from above, ") + m.t + " °C", "", hex) + text(X0, 50, t.num(m.p, 1) + " mN/m");
      out += text(X0, 196, (vi ? "thanh chắn ở " : "wall at ") + t.num(long, 1) + " nm");
      if (m.n < ALL) { out += text(X0, 213, vi ? "trong lớp chỉ đủ chỗ cho" : "the layer has room for only") + text(X0, 230, vi ? Math.round(m.n) + " trong 96 phân tử" : Math.round(m.n) + " of the 96 molecules"); }
      return out;
    }
  };
})());
