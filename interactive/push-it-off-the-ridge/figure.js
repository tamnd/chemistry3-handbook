/* Q2, chapter 4: water leaves the ridge. See figure.yaml. The still twin is figs/Q2/q2-04-push-it-off-the-ridge.py. */
chbFigure("push-it-off-the-ridge", (function () {
  var W = 440, H = 300, BLUE = "#1D4ED8", GREEN = "#166534", RED = "#BE123C";
  // angle, two bonds in pm, energy above the end in kJ/mol, largest slope in hartree/bohr
  var D = [[179.0, 95.0, 95.0, 150.2, 0.0306],
    [177.94, 92.2, 92.2, 146.12, 0.00677],
    [175.99, 92.35, 92.36, 145.31, 0.01302],
    [171.95, 92.51, 92.51, 142.19, 0.02546],
    [163.91, 92.54, 92.54, 130.29, 0.04765],
    [148.52, 92.7, 92.7, 91.9, 0.07246],
    [123.09, 93.16, 93.16, 21.75, 0.05506],
    [63.8, 95.59, 95.59, 142.62, 0.09694],
    [93.52, 94.77, 94.77, 9.39, 0.02408],
    [107.24, 94.82, 94.82, 0.54, 0.00584],
    [105.15, 94.58, 94.58, 0.02, 0.00186],
    [104.56, 94.65, 94.65, 0.0, 0.00042],
    [104.61, 94.63, 94.63, 0.0, 2e-05]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function say(k) { var a = D[k - 1][0]; return a > 170 ? "ridge" : k < 8 ? "falls" : k < 10 ? "over" : "end"; }
  function X(k) { return 40 + (k - 1) * 32; }
  function curve(c, col, f, k) {
    var p = D.map(function (d, i) { return X(i + 1).toFixed(1) + " " + f(d[col]).toFixed(1); });
    return "<path " + ink("stroke", c) + ' fill="none" stroke-width="1.6" d="M' + p.join("L") + '"/>' + p.map(function (q, i) {
      q = q.split(" ");
      return "<circle " + ink(i + 1 === k ? "fill" : "stroke", c) + (i + 1 === k ? "" : ' fill="none"') + ' cx="' + q[0] + '" cy="' + q[1] + '" r="' + (i + 1 === k ? 5 : 2.5) + '"/>';
    }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var k = Math.round(v.call), d = D[k - 1]; return { angle: d[0], height: d[3], slope: d[4], say: say(k) }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = Math.round(v.call), d = D[k - 1], h = d[0] * Math.PI / 360, i;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = [220 - 0.75 * d[1] * Math.sin(h), 34 + 0.75 * d[1] * Math.cos(h)], b = [220 + 0.75 * d[2] * Math.sin(h), 34 + 0.75 * d[2] * Math.cos(h)];
      out.push('<path stroke="currentColor" stroke-width="4" fill="none" d="M' + a[0].toFixed(1) + " " + a[1].toFixed(1) + "L220 34L" + b[0].toFixed(1) + " " + b[1].toFixed(1) + '"/>');
      out.push('<circle fill="' + RED + '" cx="220" cy="34" r="16"/>');
      [a, b].forEach(function (p) {
        out.push('<circle class="bg" stroke="currentColor" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="11"/>' + text(p[0], p[1] + 4, "H"));
      });
      out.push('<text x="220" y="39" text-anchor="middle" fill="#fff" font-size="13">O</text>');
      function A(x) { return 180 - (x - 60) * 0.62; }
      function E(x) { return 280 - x * 0.5; }
      out.push('<path stroke="currentColor" stroke-opacity="0.25" d="M' + X(k) + ' 104V280"/>');
      [60, 120, 180].forEach(function (x) { out.push(text(26, A(x) + 4, String(x), "end") + '<path stroke="currentColor" stroke-opacity="0.2" d="M32 ' + A(x) + 'H430"/>'); });
      [0, 50, 100, 150].forEach(function (x) { out.push(text(26, E(x) + 4, String(x), "end") + '<path stroke="currentColor" stroke-opacity="0.2" d="M32 ' + E(x) + 'H430"/>'); });
      out.push(curve(BLUE, 0, A, k), curve(GREEN, 3, E, k));
      out.push(text(428, 122, vi ? "góc, độ" : "angle, degrees", "end"), text(428, 220, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "end"));
      for (i = 1; i <= 13; i++) out.push(text(X(i), 296, String(i)));
      return out.join("");
    },
  };
})());
