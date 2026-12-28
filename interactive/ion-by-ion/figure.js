/* M2, chapter 10: potassium ions take the places of sodium ions in one layer, one after the other, and the layer grows.
   The still twin is figs/M2/m2-10-exchange.py. */
chbFigure("ion-by-ion", (function () {
  var W = 440, H = 360, A = 564.01, B = 628.79, WARM = "#C2410C", COOL = "#1E6091", GUEST = "#86198F";
  var ORDER = [[3, 3], [0, 4], [4, 0], [1, 1], [5, 5], [2, 4], [1, 3], [5, 1], [2, 0], [0, 0], [4, 4], [3, 1], [0, 2], [3, 5], [5, 3], [2, 2], [1, 5], [4, 2]];
  function edge(n) { return A + (B - A) * n / 18; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { share: v.n / 18, edge: edge(v.n), say: v.n === 0 || v.n === 18 ? "pure" : "mixed" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = 50 * edge(v.n) / B, big = "", small = "", x0 = 220 - 2.5 * s, y0 = 162 + 2.5 * s, i, j, k, guest, r, ink, x, y, plus;
      for (j = 0; j < 6; j++) for (i = 0; i < 6; i++) {
        plus = (i + j) % 2 === 0;
        guest = false;
        for (k = 0; k < v.n; k++) if (ORDER[k][0] === i && ORDER[k][1] === j) guest = true;
        r = (guest ? 0.45 : plus ? 0.36 : 0.59) * s;
        ink = guest ? GUEST : plus ? WARM : COOL;
        x = (x0 + s * i).toFixed(1);
        y = y0 - s * j;
        k = '<circle cx="' + x + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" style="fill:color-mix(in srgb, ' + ink + (plus ? " 45%" : " 20%") + ", var(--bg, #fff));stroke:" + ink + '" stroke-width="1.4"/><text class="lab" text-anchor="middle" x="' + x + '" y="' + (y + 5).toFixed(1) + '">' + (guest ? "K" : plus ? "Na" : "\u2212") + "</text>";
        if (plus) small += k; else big += k;
      }
      return decimals('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + big + small +
        '<text class="lab" text-anchor="middle" x="220" y="346">' + (vi ? "cạnh ô mạng " : "edge of the cell ") + edge(v.n).toFixed(1) + " pm</text>", t);
    },
  };
})());
