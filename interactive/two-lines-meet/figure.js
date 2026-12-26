/* F7, chapter 14: two lines whose atoms change places faster and faster; see figure.yaml. */
chbFigure("two-lines-meet", (function () {
  var W = 440, H = 280;

  function curve(x, d, k) {                                     // x and d in waves per second, k in jumps per second
    var q = Math.PI / k * (x - d / 2) * (x + d / 2);
    return d * d / (2 * k) / (x * x + q * q);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.pow(10, v.fast / 10), need = Math.PI * v.apart / Math.sqrt(2);
      return { jumps: k, need: need, say: k < need ? "two" : k < 3 * need ? "wide" : "one" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, d = "", high = 0, all = [];
      function px(x) { return 220 + 200 * x / 6000; }
      for (i = 0; i <= 800; i++) { x = -6000 + 15 * i; all.push([x, curve(x, v.apart, m.jumps)]); high = Math.max(high, all[i][1]); }
      all.forEach(function (p, i) { d += (i ? "L" : "M") + t.f2(px(p[0])) + " " + t.f2(230 - 190 * p[1] / high); });
      [-0.5, 0.5].forEach(function (s) { out += '<line x1="' + t.f2(px(s * v.apart)) + '" x2="' + t.f2(px(s * v.apart)) + '" y1="30" y2="240" stroke="#94A3B8" stroke-dasharray="4 4"/>'; });
      out += '<line x1="20" x2="420" y1="230" y2="230" stroke="#6B7280"/><path fill="none" stroke="#1D4ED8" stroke-width="2.4" d="' + d + '"/>';
      [-6000, -3000, 0, 3000, 6000].forEach(function (x) {
        out += '<line x1="' + px(x) + '" x2="' + px(x) + '" y1="230" y2="236" stroke="#6B7280"/><text class="lab" x="' + (px(x) + (x === -6000 ? 8 : x === 6000 ? -10 : 0)) + '" y="254" text-anchor="middle">' + String(x).replace("-", "−") + "</text>";
      });
      return out;
    },
  };
})());
