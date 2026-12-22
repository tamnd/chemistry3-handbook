/* P2, chapter 8: the oxonium ions in a cube of 55 nm against the pH. The same cube as in
   figs/P2/p2-08-factor-of-ten.py: one ion at pH 5. */
chbFigure("factor-of-ten", (function () {
  var W = 420, H = 230, S = 200, X0 = 20, Y0 = 15, places = [], seed = 20261222;

  // A small generator with a fixed start, so that each reader sees the same places.
  function next() { seed = (seed * 48271) % 2147483647; return seed / 2147483647; }
  while (places.length < 1000) {
    var gap = places.length < 10 ? 45 : places.length < 100 ? 13 : 3.6, tries = 0, p, free;
    do {
      p = [6 + (S - 12) * next(), 6 + (S - 12) * next()];
      free = places.every(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1]) > gap; });
      tries += 1;
    } while (!free && tries < 60);
    places.push(p);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.pow(10, 5 - v.ph);
      return { ions: n, conc: 1000 * Math.pow(10, -v.ph),
        say: n < 0.95 ? "rare" : n < 11 ? "few" : n < 300 ? "many" : "full" };
    },
    draw: function (v, m, t) {
      var n = Math.max(1, Math.round(m.ions)), r = n < 30 ? 5 : n < 200 ? 3.4 : 2.1, x = X0 + S + 40;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>',
        '<rect class="box" x="' + X0 + '" y="' + Y0 + '" width="' + S + '" height="' + S + '"/>'];
      places.slice(0, n).forEach(function (p) {
        out.push('<circle class="dot-a" cx="' + t.f2(X0 + p[0]) + '" cy="' + t.f2(Y0 + p[1]) + '" r="' + r + '"/>');
      });
      // the scale at the right, from 2 to 7
      out.push('<line class="axis" x1="' + x + '" y1="' + Y0 + '" x2="' + x + '" y2="' + (Y0 + S) + '"/>');
      for (var k = 2; k <= 7; k++) {
        var y = Y0 + S * (k - 2) / 5;
        out.push('<line class="axis" x1="' + (x - 4) + '" y1="' + y + '" x2="' + (x + 4) + '" y2="' + y + '"/>',
          '<text class="num" x="' + (x + 12) + '" y="' + (y + 4) + '">' + k + '</text>');
      }
      out.push('<circle class="dot-a" cx="' + x + '" cy="' + t.f2(Y0 + S * (v.ph - 2) / 5) + '" r="6"/>',
        '<text class="lab" x="' + (x + 40) + '" y="' + t.f2(Y0 + S / 2) + '">pH</text>');
      return out.join("");
    },
  };
})());
