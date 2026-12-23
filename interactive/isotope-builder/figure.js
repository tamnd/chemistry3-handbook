/* S13, chapter 3: ten protons and as many neutrons as the reader gives. A bar shows the share of the isotope in the air. */
chbFigure("isotope-builder", (function () {
  var W = 400, H = 220, SHARES = { 10: 90.48, 11: 0.27, 12: 9.25 }, PROTON = "#BE123C", NEUTRON = "#6B7280", BAR = "#B45309";
  // places of a heap: the points of a triangular grid, sorted by their distance from the middle
  var PLACES = (function () {
    var p = [], i, j;
    for (i = -4; i <= 4; i++) for (j = -4; j <= 4; j++) p.push([i + j / 2 + 0.17, j * Math.sqrt(3) / 2 + 0.11]);
    return p.sort(function (a, b) { return Math.hypot(a[0], a[1]) - Math.hypot(b[0], b[1]); });
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { a: 10 + v.n, share: SHARES[v.n] || 0, say: SHARES[v.n] ? "air" : "gone" }; },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y, p = 0, plus, n;
      for (k = 0; k < m.a; k++) {
        x = 105 + 21 * PLACES[k][0]; y = 100 + 21 * PLACES[k][1];
        // the protons are spread through the heap: the k-th place is a proton when their share asks for one more
        plus = Math.round((k + 1) * 10 / m.a) > p;
        if (plus) p += 1;
        out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="10.3" style="fill:' + (plus ? PROTON : NEUTRON) + '"/>';
        if (plus) out += '<path d="M' + t.f2(x - 5) + " " + t.f2(y) + "h10M" + t.f2(x) + " " + t.f2(y - 5) + 'v10" style="stroke:#fff;stroke-width:1.8"/>';
      }
      out += '<text class="lab" style="font-size:16px" x="105" y="205" text-anchor="middle">neon-' + m.a + "</text>";
      for (n = 8; n <= 14; n++) {
        x = 226 + 25 * (n - 8); y = 1.4 * (SHARES[n] || 0);
        if (y) out += '<rect x="' + (x - 8) + '" y="' + t.f2(180 - y) + '" width="16" height="' + t.f2(y) + '" style="fill:' + BAR + ";opacity:" + (n === v.n ? 1 : 0.35) + '"/>';
        out += '<text class="' + (n === v.n ? "lab" : "num") + '" x="' + x + '" y="198" text-anchor="middle">' + (10 + n) + "</text>";
        if (n === v.n) out += '<rect x="' + (x - 11) + '" y="185" width="22" height="18" style="fill:none;stroke:' + BAR + ';stroke-width:1.5"/>';
      }
      return out + '<line class="axis" x1="212" y1="180" x2="390" y2="180"/>';
    }
  };
})());
