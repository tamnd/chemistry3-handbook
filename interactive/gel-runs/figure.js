/* B1, chapter 13: a gel with its ladder while it runs; see figure.yaml. */
chbFigure("gel-runs", (function () {
  var W = 460, H = 420, TOP = 70, MM = 6.4, BLUE = "#1E40AF", LADDER = [250, 150, 100, 75, 50, 37, 25, 20, 15, 10];
  /* kg/mol, mg in the soup, and 1 for like T in charge, oil, partner, size */
  var SOUP = [[30, 30, 1, 1, 1, 1], [110, 800, 1, 1, 0, 0], [26.6, 1200, 0, 1, 0, 1], [36, 900, 1, 0, 0, 1], [31.2, 80, 1, 1, 0, 1], [150, 1990, 0, 0, 0, 0]];
  var NAMES = { en: ["ladder", "1 soup", "2 charge", "3 oil", "4 partner", "5 size"], vi: ["thang", "1 súp", "2 điện tích", "3 dầu", "4 bạn ghép", "5 cỡ"] };
  function end(mass) { return (2.615 - Math.log(mass) / Math.LN10) / 0.035; }
  function shares(lane) {
    var mg = SOUP.map(function (p) { return p.slice(2, 1 + lane).reduce(function (m, like) { return m * (like ? 0.88 : 0.02); }, p[1]); });
    var all = mg.reduce(function (a, b) { return a + b; }, 0);
    return mg.map(function (m) { return m / all; });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.run / 100, seen = [], n = 1, say;
      shares(v.lane).forEach(function (s, i) { if (s >= 0.02) seen.push(r * end(SOUP[i][0])); });
      seen.sort(function (a, b) { return a - b; });
      for (var i = 1; i < seen.length; i++) if (seen[i] - seen[i - 1] >= 1) n += 1;
      say = v.run < 30 ? "start" : v.run < 100 ? "going" : v.lane === 5 ? "one" : shares(v.lane)[0] < 0.02 ? "hidden" : "end";
      return { band: r * end(30), gap: r * (end(10) - end(250)), lines: n, say: say };
    },
    draw: function (v, m, t) {
      var names = NAMES[t.lang] || NAMES.en, r = v.run / 100, svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      svg += '<rect x="44" y="' + (TOP - 14) + '" width="408" height="' + (50 * MM + 20) + '" fill="#EEF2F7" stroke="#6B7280" stroke-width="1.2"/>';
      function band(x, mass, dark) {
        svg += '<rect x="' + (x - 26) + '" y="' + t.f2(TOP + r * end(mass) * MM - 2.5) + '" width="52" height="5" rx="2" fill="' + BLUE + '" fill-opacity="' + t.f2(dark) + '"/>';
      }
      for (var lane = 0; lane < 6; lane++) {
        var x = 80 + 67 * lane, on = lane === v.lane;
        if (on) svg += '<rect x="' + (x - 31) + '" y="' + (TOP - 10) + '" width="62" height="' + (50 * MM + 12) + '" fill="none" stroke="#B45309" stroke-width="2"/>';
        svg += '<text class="lab" x="' + x + '" y="' + (lane % 2 ? 22 : 44) + '" text-anchor="middle" style="font-size:15px' + (on ? ";font-weight:bold" : "") + '">' + names[lane] + "</text>";
        if (lane === 0) LADDER.forEach(function (mass) { band(x, mass, 0.75); });
        else shares(lane).forEach(function (s, i) { if (s >= 0.02) band(x, SOUP[i][0], Math.min(1, 0.25 + 1.2 * Math.sqrt(s))); });
      }
      if (r >= 0.6) [250, 100, 50, 25, 10].forEach(function (mass) {
        svg += '<text class="lab" x="38" y="' + t.f2(TOP + r * end(mass) * MM + 5) + '" text-anchor="end" style="font-size:15px">' + mass + "</text>";
      });
      return svg;
    }
  };
})());
