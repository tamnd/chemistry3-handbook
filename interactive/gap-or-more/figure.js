/* F3, chapter 8: the gaps of all 6435 deals, counted in the page. The masses are in units of 0.00001 g above 2.29 g. */
chbFigure("gap-or-more", (function () {
  var W = 400, H = 190, GAP = "#5B3E8C", X0 = 40, X1 = 390, Y0 = 152, TOP = 1300;
  var CARDS = [1143, 890, 816, 1182, 869, 940, 849, 889, 2017, 1986, 2010, 2001, 2024, 2010, 2028], GAPS = [], BINS = {};

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function sum(a) { return a.reduce(function (p, q) { return p + q; }, 0); }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, more) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>';
  }
  /* A gap is (sum of the seven)/7 - (sum of the eight)/8. It is kept as a whole number, 5600 for one milligram. */
  (function () {
    var all = sum(CARDS);
    function deal(from, left, s) {
      if (left === 0) { GAPS.push(15 * s - 7 * all); return; }
      for (var i = from; i <= 15 - left; i++) deal(i + 1, left - 1, s + CARDS[i]);
    }
    deal(0, 7, 0);
    GAPS.forEach(function (g) {
      var k = Math.floor(Math.abs(g) / 2800), key = g < 0 ? -k - 1 : k;
      BINS[key] = (BINS[key] || 0) + 1;
    });
  })();
  function X(v) { return (X0 + X1) / 2 + (X1 - X0) * v / 24; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = GAPS.filter(function (g) { return Math.abs(g) >= 5600 * v.size; }).length, p = 100 * n / GAPS.length;
      return { ways: n, percent: round(p, 100), say: n === 1 ? "one" : p < 5 ? "seldom" : "often" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, h, inside;
      for (k = -24; k < 24; k++) {
        if (!BINS[k]) continue;
        h = 134 * BINS[k] / TOP;
        inside = k >= 0 ? k < 2 * v.size : -k - 1 < 2 * v.size;
        out.push('<rect x="' + t.f2(X(k / 2)) + '" y="' + t.f2(Y0 - h) + '" width="' + t.f2(X(0.5) - X(0)) + '" height="' + t.f2(h) + '" stroke-width="0.6" fill-opacity="' + (inside ? 0.15 : 0.85) + '" style="' + ink("fill", GAP) + ";" + ink("stroke", GAP) + '"/>');
      }
      [-v.size, v.size].forEach(function (x) { out.push(line(X(x), Y0, X(x), 14, GAP, 1.2, 'stroke-dasharray="4 3"')); });
      out.push(line(X(10.636), 74, X(10.636), Y0 - 6, GAP, 1.8), '<path d="M' + t.f2(X(10.636) - 4) + " " + (Y0 - 9) + "h8l-4 7z" + '" style="' + ink("fill", GAP) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = -12; k <= 12; k += 4) out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 5) + '"/>', text("num", X(k), Y0 + 19, t.num(k, 0)));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="12"/>');
      for (k = 0; k <= 1000; k += 500) out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y0 - 134 * k / TOP) + '" x2="' + X0 + '" y2="' + t.f2(Y0 - 134 * k / TOP) + '"/>', text("num", X0 - 8, Y0 - 134 * k / TOP + 4, t.num(k, 0), "end"));
      return out.join("");
    },
  };
})());
