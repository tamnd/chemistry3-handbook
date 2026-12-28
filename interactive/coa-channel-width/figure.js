/* T6, chapter 10: how much is gone along a channel whose walls take all that reaches them. See figure.yaml. */
chbFigure("coa-channel-width", (function () {
  var W = 440, H = 290, L = 48, R = 415, FOOT = 236, TOP = 84, LONG = 0.16;

  function px(z) { return L + (R - L) * z / LONG; }
  function py(y) { return FOOT - (FOOT - TOP) * y; }
  function rate(v) { return 4 * 2.98 * 1.0e-4 / (v.u * v.w * v.w * 1.0e-6); }  /* in 1/m */

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = rate(v), end = Math.log(20) / k;
      return { mm: 1000 * end, ten: 100 * (1 - Math.exp(-0.1 * k)), channels: 100 / (v.w * v.w), say: end < 0.03 ? "short" : end < 0.1 ? "middle" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], a = "", i, z, k = rate(v), h = 9 * v.w, end = m.mm / 1000;
      [0, 0.5, 1].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, 1) + "</text>");
      });
      [0, 40, 80, 120, 160].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y / 1000)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 10) + '"/>');
      out.push('<path class="axis" d="M' + L + " " + t.f2(42 - h) + "H" + R + "M" + L + " " + t.f2(42 + h) + "H" + R + '"/>');
      for (i = 0; i <= 100; i++) { z = LONG * i * i / 10000; a += (i ? "L" : "M") + t.f2(px(z)) + " " + t.f2(py(1 - Math.exp(-k * z))); }
      out.push('<path class="ref" d="M' + L + " " + t.f2(py(0.95)) + "H" + R + '"/><path class="line" d="' + a + '"/>');
      if (end <= LONG) out.push('<path class="ref" d="M' + t.f2(px(end)) + " " + t.f2(42 - h) + "V" + FOOT + '"/><circle class="dot" r="5" cx="' + t.f2(px(end)) + '" cy="' + t.f2(py(0.95)) + '"/>');
      out.push('<text class="lab" x="4" y="' + (TOP - 14) + '" text-anchor="start">' + (vi ? "đã hết" : "gone") + '</text><text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "chiều dài kênh, mm" : "length of the channel, mm") + "</text>");
      return out.join("");
    },
  };
})());
