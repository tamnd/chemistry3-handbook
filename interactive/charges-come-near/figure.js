/* I2, chapter 4: six negative charges come to a metal on the axes, and the five levels go apart about a mean that stays. See figure.yaml. */
chbFigure("charges-come-near", (function () {
  var W = 480, H = 280, CX = 118, CY = 138, X = 320, Y = 164, K = 0.0245;           // K: pixels for one per centimetre
  var AIMS = "#7C3AED", BETWEEN = "#0F766E", CHARGE = "#1D4ED8";
  function gap(pm) { return 8500 * Math.pow(205 / pm, 5); }
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function line(a, b, c, d, style) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gap(v.pm);
      return { gap: Math.round(g), kj: Math.round(0.119627 * g) / 10, lift: Math.round(833612 / v.pm), say: v.pm > 340 ? "far" : v.pm > 205 ? "opens" : "there" };
    },
    draw: function (v, m, t) {
      var g = gap(v.pm), r = 0.25 * v.pm, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the picture: up, down, left, right, and one to the front and one to the back
      [[0, -1], [-1, 0], [1, 0], [0, 1], [0.42, -0.3], [-0.42, 0.3]].forEach(function (p) {
        out.push(line(CX, CY, CX + 104 * p[0], CY + 104 * p[1], "stroke:#8A94A3;stroke-width:1"));
      });
      [[0.42, -0.3, 8], [0, -1, 10], [-1, 0, 10], [1, 0, 10], [0, 1, 10], [-0.42, 0.3, 12]].forEach(function (p, i) {
        var x = CX + r * p[0], y = CY + r * p[1];
        if (i === 1) out.push('<circle cx="' + CX + '" cy="' + CY + '" r="13" fill="#CBD5E1" stroke="#1F2937" stroke-width="1.2"/>');
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + p[2] + '" fill="#C3D1F6" stroke="' + CHARGE + '" stroke-width="1.4"/>',
          line(x - 0.5 * p[2], y, x + 0.5 * p[2], y, "stroke:" + CHARGE + ";stroke-width:2.2"));
      });
      out.push(word(CX, 270, v.pm + " pm", "middle"));
      out.push(line(X - 80, Y, X + 80, Y, "stroke:#8A94A3;stroke-width:1.2;stroke-dasharray:4 4"), word(X + 86, Y + 5, vi ? "trung bình" : "mean", "start", "fill:#6B7280"));
      [[2, 0.6, AIMS, vi ? "hướng vào" : "aim at a charge", -10], [3, -0.4, BETWEEN, vi ? "ở giữa" : "aim between", 20]].forEach(function (s) {
        var y = Y - K * g * s[1], a, k;
        for (k = 0; k < s[0]; k += 1) { a = X + (k - s[0] / 2) * 46 + 4; out.push(line(a, y, a + 38, y, "stroke:" + s[2] + ";stroke-width:3.5")); }
        out.push(word(X, y + s[4], s[3], "middle", lit(s[2])));
      });
      return out.join("");
    },
  };
})());
