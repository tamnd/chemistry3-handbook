/* O3, chapter 9: two shapes, two products and a door that you choose; see figure.yaml. */
chbFigure("door-by-door", (function () {
  var W = 440, H = 280, A = "#4C5FA8", B = "#8A6A2B", K = 0.1, KA = 0.1, KB = 10, DOORS = [0, 1, 10, 100, 1000], TIMES = [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100];
  /* A, B, P_A and P_B at the time s, exact: two straight-line equations with two constants of decay */
  function now(d, s) {
    var a0 = 1 / (1 + K), b0 = K / (1 + K);
    function grown(l) { return (1 - Math.exp(-l * s)) / l; }
    if (d === 0) return [a0 * Math.exp(-KA * s), b0 * Math.exp(-KB * s), KA * a0 * grown(KA), KB * b0 * grown(KB)];
    var p = KA + K * d, q = KB + d, root = Math.sqrt((p - q) * (p - q) + 4 * K * d * d), l1 = (p + q - root) / 2, l2 = (p + q + root) / 2;
    /* A = c1 e^(-l1 s) + c2 e^(-l2 s), and B = ((p - l) / d) times each term */
    var g1 = (p - l1) / d, g2 = (p - l2) / d, c1 = (b0 - g2 * a0) / (g1 - g2), c2 = a0 - c1, e1 = Math.exp(-l1 * s), e2 = Math.exp(-l2 * s);
    return [c1 * e1 + c2 * e2, c1 * g1 * e1 + c2 * g2 * e2, KA * (c1 * grown(l1) + c2 * grown(l2)), KB * (c1 * g1 * grown(l1) + c2 * g2 * grown(l2))];
  }
  function ratio(d, s) { var r = now(d, s); return r[3] / r[2]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = DOORS[v.door], s = TIMES[v.time - 1], r = now(d, s), x = r[3] / r[2];
      return { ratio: x, made: 100 * (r[2] + r[3]), say: v.door === 4 ? "wide" : v.time < 3 ? "early" : v.door === 0 ? "closed" : "narrow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", d = DOORS[v.door], s = TIMES[v.time - 1], r = now(d, s), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(px, py, words, more) { out += '<text class="lab" x="' + t.f2(px) + '" y="' + t.f2(py) + '"' + (more || "") + ">" + words + "</text>"; }
      function line(x1, y1, x2, y2, ink, w, more) { out += '<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" stroke="' + ink + '" stroke-width="' + w + '"' + (more || "") + "/>"; }
      var mid = ' text-anchor="middle"', P = 'P<tspan font-size="9" dy="3">', E = "</tspan>";
      /* four tanks: the shapes on top, the products under them */
      [[r[0], 20, 40, A, "A"], [r[1], 110, 40, B, "B"], [r[2], 20, 160, A, P + "A" + E], [r[3], 110, 160, B, P + "B" + E]].forEach(function (k) {
        var h = 70 * k[0];
        out += '<rect x="' + k[1] + '" y="' + t.f2(k[2] + 70 - h) + '" width="60" height="' + t.f2(h) + '" fill="' + k[3] + '"/><rect x="' + k[1] + '" y="' + k[2] + '" width="60" height="70" fill="none" stroke="' + k[3] + '" stroke-width="1.6"/>';
        text(k[1] + 30, k[2] - 8, k[4], mid);
        text(k[1] + 30, k[2] + 86, t.num(100 * k[0], 1) + " %", mid);
      });
      line(82, 75, 108, 75, "#6B7280", v.door ? 1 + 1.6 * v.door : 1, v.door ? "" : ' stroke-dasharray="2 4"');
      /* the ratio against time, on a scale of powers of ten */
      var X0 = 232, X1 = 420, Y0 = 210, Y1 = 40, path = "", i, u, val;
      function px(q) { return X0 + (X1 - X0) * (Math.log(q) / Math.LN10 + 2) / 4; }
      function py(q) { return Y0 - (Y0 - Y1) * q / 10.5; }
      [0, 2, 4, 6, 8, 10].forEach(function (q) { line(X0, py(q), X1, py(q), "#9CA3AF", 0.5); text(X0 - 6, py(q) + 4, String(q), ' text-anchor="end"'); });
      [[0.01, "0.01"], [0.1, "0.1"], [1, "1"], [10, "10"], [100, "100"]].forEach(function (q) { line(px(q[0]), Y0, px(q[0]), Y0 + 4, "currentColor", 1); text(px(q[0]), Y0 + 18, vi ? q[1].replace(".", ",") : q[1], mid); });
      line(X0, Y0, X1, Y0, "currentColor", 1.2);
      line(X0, Y0, X0, Y1, "currentColor", 1.2);
      for (i = 0; i <= 80; i++) {
        u = Math.pow(10, -2 + i / 20);
        val = ratio(d, u);
        path += (i ? "L" : "M") + t.f2(px(u)) + " " + t.f2(py(val));
      }
      out += '<path d="' + path + '" fill="none" stroke="#0F6868" stroke-width="2.4"/><circle cx="' + t.f2(px(s)) + '" cy="' + t.f2(py(m.ratio)) + '" r="5" fill="#0F6868"/>';
      text(X0 - 12, 24, (vi ? "tỉ số " : "ratio ") + P + "B" + E + '<tspan dy="-3">&#160;: P</tspan><tspan font-size="9" dy="3">A</tspan>');
      text((X0 + X1) / 2, 246, vi ? "thời gian, s" : "time, s", mid);
      text(20, 272, (vi ? "mô hình; cửa: " : "model; door: ") + (d ? d + (vi ? " mỗi giây" : " per second") : (vi ? "đóng" : "closed")));
      text(420, 272, (vi ? "sau " : "after ") + (vi ? String(s).replace(".", ",") : s) + " s", ' text-anchor="end"');
      return out;
    }
  };
})());
