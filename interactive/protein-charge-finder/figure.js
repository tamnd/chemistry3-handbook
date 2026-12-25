/* B1, chapter 13: which charges make four peaks agree on one mass; see figure.yaml. */
chbFigure("protein-charge-finder", (function () {
  var W = 460, H = 420, PEAKS = [[1590.46, 0.45], [1431.52, 1], [1301.47, 0.9], [1193.10, 0.35]], BLUE = "#1D4ED8", BROWN = "#B45309";
  function mass(v, i) { return (v.charge + i) * (PEAKS[i][0] - 1.0073); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = PEAKS.map(function (p, i) { return mass(v, i); });
      return { first: all[0], last: all[3], spread: Math.max.apply(null, all) - Math.min.apply(null, all), say: v.charge < 9 ? "low" : v.charge > 9 ? "high" : "right" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var mean = PEAKS.reduce(function (a, p, i) { return a + mass(v, i) / 4; }, 0);
      function across(p) { return 60 + 340 * (p - 1150) / 480; }
      function up(q) { return 332 - 0.068 * (q - mean); }
      function text(x, y, words, anchor, more) { svg += '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '" style="font-size:15px' + (more || "") + '">' + words + "</text>"; }
      text(14, 24, vi ? "phổ, với số proton đã thử" : "the spectrum, with the protons that you try", "start");
      svg += '<line x1="40" y1="170" x2="440" y2="170" stroke="#6B7280" stroke-width="1.5"/>';
      text(440, 212, "m/z", "end");
      text(14, 246, vi ? "khối lượng tính từ mỗi đỉnh, g/mol; đường đứt: trung bình" : "the mass from each peak, g/mol; broken line: their mean", "start");
      svg += '<line x1="40" y1="332" x2="440" y2="332" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="5 4"/>';
      PEAKS.forEach(function (p, i) {
        var x = across(p[0]), q = mass(v, i), h = 90 * p[1];
        svg += '<path d="M' + t.f2(x - 7) + " 170 L" + t.f2(x) + " " + t.f2(170 - h) + " L" + t.f2(x + 7) + ' 170 Z" fill="' + BLUE + '"/>';
        text(x, 170 - h - 8, (v.charge + i) + "+", "middle", ";font-weight:bold");
        text(x, 190, t.num(p[0], 1), "middle");
        svg += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(up(q)) + '" r="6" fill="' + BROWN + '"/>';
        text(x, up(q) > 333 ? up(q) + 22 : up(q) - 12, t.num(q, 0), "middle");
      });
      return svg;
    }
  };
})());
