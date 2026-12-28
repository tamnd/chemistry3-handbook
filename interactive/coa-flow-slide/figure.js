/* T6, chapter 10: the rate of a grain against the speed of the stream. See figure.yaml. */
chbFigure("coa-flow-slide", (function () {
  var W = 440, H = 290, L = 48, R = 415, FOOT = 236, TOP = 52, MOST = 4;

  function px(u) { return L + (R - L) * u / 16; }
  function py(y) { return FOOT - (FOOT - TOP) * y / MOST; }
  function rate(s, u) { return u === 0 ? 0 : 1 / (1 / s + 1 / Math.sqrt(u)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = rate(v.s, v.u), film = r / Math.sqrt(v.u), gain = 100 * (rate(v.s, 2 * v.u) / r - 1);
      return { rate: r, film: 100 * film, gain: gain, say: gain < 3 ? "flat" : gain > 25 ? "steep" : "bend" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], a = "", b = "", i, u, g = "M" + L + " " + t.f2(py(v.s)) + "H" + R;
      [0, 1, 2, 3, 4].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [0, 4, 8, 12, 16].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 12) + "V" + FOOT + "H" + (R + 10) + '"/>');
      for (i = 0; i <= 80; i++) {
        u = 16 * i * i / 6400;
        a += (i ? "L" : "M") + t.f2(px(u)) + " " + t.f2(py(rate(v.s, u)));
        b += (i ? "L" : "M") + t.f2(px(u)) + " " + t.f2(py(Math.sqrt(u)));
      }
      out.push('<path class="ref" d="' + g + b + '"/><path class="line" d="' + a + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(v.u)) + '" cy="' + t.f2(py(m.rate)) + '"/>');
      out.push('<text class="lab" x="6" y="22" text-anchor="start">' + (vi ? "tốc độ phản ứng" : "rate") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "tốc độ dòng, mức đầu = 1" : "speed of the stream, first speed = 1") + "</text>");
      return out.join("");
    },
  };
})());
