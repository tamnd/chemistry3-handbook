/* B1, chapter 1: a hundred copies in a cell that grows. The places of the dots in the ball are by chance with a fixed start, and they stay
   when the ball grows. See figure.yaml. */
chbFigure("cell-size", (function () {
  var W = 420, H = 272, PX = 13.7, CX = 190, CY = 122, DOTS = [], s = 8;
  function chance() { s = s * 16807 % 2147483647; return s / 2147483647; }
  for (var i = 0; i < 40; i++) chance();
  for (i = 0; i < 100; i++) {                           // even in the ball: the third power of the distance is even
    var d = Math.pow(chance(), 1 / 3), z = 2 * chance() - 1, a = 2 * Math.PI * chance(), q = d * Math.sqrt(1 - z * z);
    DOTS.push([q * Math.cos(a), d * z]);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var volume = Math.pow(10, v.n / 10);
      return { volume: volume, wide: Math.pow(6 * volume / Math.PI, 1 / 3), conc: 100 / 6.02214076e23 / (volume * 1e-15) * 1e9,
        say: v.n <= 5 ? "small" : v.n >= 32 ? "large" : "middle" };
    },
    draw: function (v, m, t) {
      var r = m.wide / 2 * PX, dot = Math.min(2.2, 0.14 * r), f2 = t.f2;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><circle fill="#EEF5FB" stroke="#1F2328" stroke-width="1.6" cx="' + CX + '" cy="' + CY + '" r="' + f2(r + 1) + '"/>';
      DOTS.forEach(function (p) { out += '<circle fill="#0F766E" cx="' + f2(CX + (r - dot) * p[0]) + '" cy="' + f2(CY - (r - dot) * p[1]) + '" r="' + f2(dot) + '"/>'; });
      out += '<line class="axis" x1="334" x2="' + f2(334 + 5 * PX) + '" y1="244" y2="244"/><line class="axis" x1="334" x2="334" y1="240" y2="248"/><line class="axis" x1="' + f2(334 + 5 * PX) + '" x2="' + f2(334 + 5 * PX) + '" y1="240" y2="248"/>';
      return out + '<text class="lab" x="' + f2(334 + 2.5 * PX) + '" y="265" text-anchor="middle">5 µm</text>';
    }
  };
})());
