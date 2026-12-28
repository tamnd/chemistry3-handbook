/* P10, chapter 6: seven invented groups, their share of cancers with its uncertainty, and the straight line. See figure.yaml. */
chbFigure("dse-dots-and-a-line", (function () {
  var W = 440, H = 310, X0 = 46, X1 = 424, Y0 = 258, Y1 = 30, SHARE = 0.39, EACH = 1e-4, DOSES = [20, 50, 100, 150, 200, 250, 300];
  var THROWS = [      // numbers of a normal distribution, from random.Random(27), (1), (3), (6) and (7) in Python; the first is the one of the still picture
    [-0.93, -1.25, 0.64, -0.18, 1.71, 0.74, -0.48],
    [1.29, 1.45, 0.07, -0.76, -1.09, 0.03, -1.02],
    [0.09, 1.25, -0.93, 0.99, -0.26, -0.26, 1.9],
    [0.5, -1.79, -0.78, 0.07, 1.47, 0.0, -1.66],
    [-0.26, 0.51, -0.23, -0.32, -0.93, -0.21, 1.11],
  ];
  function wide(v) { return Math.sqrt(SHARE * (1 - SHARE) / (1000 * v.people)); }
  function share(v, i) { return SHARE + EACH * DOSES[i] + THROWS[v.play - 1][i] * wide(v); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = wide(v), i, low = 0, edge = 2 * u / EACH;
      for (i = 0; i < 7; i++) if (share(v, i) < SHARE) low++;
      return { bar: 200 * u, edge: edge, low: low, say: edge > 300 ? "none" : edge > 75 ? "part" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, u = wide(v);
      function x(d) { return X0 + (X1 - X0) * d / 320; }
      function y(s) { return Math.max(Y1, Math.min(Y0, Y0 - (Y0 - Y1) * (s - 35) / 12)); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + Y1 + '" width="' + t.f2(x(Math.min(320, m.edge)) - X0) + '" height="' + (Y0 - Y1) + '" fill="#94A3B8" fill-opacity="0.3"/>');
      for (i = 35; i <= 47; i += 2) {
        out.push('<path d="M' + X0 + " " + t.f2(y(i)) + "H" + X1 + '" stroke="' + (i === 39 ? "#374151" : "#CBD5E1") + '" stroke-width="' + (i === 39 ? 1.4 : 0.8) + '"/>');
        out.push('<text class="num" x="' + (X0 - 8) + '" y="' + t.f2(y(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 300; i += 50) out.push('<text class="num" x="' + t.f2(x(i)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + i + "</text>");
      out.push('<text class="num" x="' + (X0 - 30) + '" y="18" text-anchor="start">' + (vi ? "số người mắc ung thư trong mỗi 100 người" : "people with a cancer, of each 100") + "</text>");
      out.push('<text class="num" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + (vi ? "liều của mỗi người trong nhóm, mSv" : "dose of each person in the group, mSv") + "</text>");
      out.push('<path d="M' + (X1 - 122) + ' 14h18" stroke="#374151" stroke-width="1.4"/><text class="num" x="' + X1 + '" y="18" text-anchor="end">' + (vi ? "khi không có liều" : "without the dose") + "</text>");
      out.push('<path d="M' + t.f2(x(0)) + " " + t.f2(y(39)) + "L" + t.f2(x(320)) + " " + t.f2(y(42.2)) + '" stroke="#1D4ED8" stroke-width="2" stroke-dasharray="6 4"/>');
      for (i = 0; i < 7; i++) {
        var s = 100 * share(v, i), a = t.f2(y(s - 200 * u)), b = t.f2(y(s + 200 * u)), q = x(DOSES[i]);
        out.push('<path d="M' + t.f2(q) + " " + a + "V" + b + "M" + t.f2(q - 5) + " " + a + "h10M" + t.f2(q - 5) + " " + b + 'h10" stroke="#374151" stroke-width="1.6"/>');
        out.push('<circle cx="' + t.f2(q) + '" cy="' + t.f2(y(s)) + '" r="5" fill="#ffffff" stroke="#374151" stroke-width="2"/>');
      }
      return out.join("");
    },
  };
})());
