/* T6, chapter 10: a still film and a surface in a row. The slider changes the surface. See figure.yaml. */
chbFigure("coa-slide-the-surface", (function () {
  var W = 440, H = 290, L = 42, WALL = 178, FILM = 92, L2 = 262, R = 415, FOOT = 226, TOP = 66;

  function py(y) { return FOOT - (FOOT - TOP) * y; }
  function px(x) { return L2 + (R - L2) * x / 20; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.pow(10, v.s), left = 1 / (1 + r);
      return { ratio: r, left: left, rate: r * left, share: 100 * (1 - left), say: left > 0.8 ? "surface" : left < 0.2 ? "film" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], a = "", i, x;
      [0, 0.5, 1].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + WALL + '" y2="' + t.f2(py(y)) + '"/><line class="grid" x1="' + L2 + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, 1) + '</text><text class="num" x="' + (L2 - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, 1) + "</text>");
      });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 14) + "V" + FOOT + "H" + (WALL + 22) + "M" + L2 + " " + (TOP - 14) + "V" + FOOT + "H" + (R + 10) + '"/>');
      out.push('<path class="axis" d="M' + WALL + " " + (TOP - 14) + "V" + FOOT + '"/><path class="ref" d="M' + FILM + " " + (TOP - 14) + "V" + FOOT + '"/>');
      for (i = 0; i <= 80; i++) { x = i / 4; a += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(x / (1 + x))); }
      out.push('<path class="line" d="' + a + '"/><path class="ref" d="M' + L2 + " " + t.f2(py(1)) + "H" + R + '"/>');
      out.push('<path class="path" d="M' + L + " " + t.f2(py(1)) + "H" + FILM + "L" + WALL + " " + t.f2(py(m.left)) + '"/>');
      out.push('<circle class="dot" r="5" cx="' + WALL + '" cy="' + t.f2(py(m.left)) + '"/><circle class="dot" r="5" cx="' + t.f2(px(m.ratio)) + '" cy="' + t.f2(py(m.rate)) + '"/>');
      [0, 5, 10, 15, 20].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<text class="lab" x="6" y="28" text-anchor="start">' + (vi ? "nồng độ" : "concentration") + '</text><text class="lab" x="' + (L2 - 24) + '" y="28" text-anchor="start">' + (vi ? "tốc độ, màng = 1" : "rate, film = 1") + "</text>");
      out.push('<text class="lab" x="' + ((FILM + WALL) / 2) + '" y="' + (FOOT + 18) + '" text-anchor="middle">' + (vi ? "màng" : "film") + "</text>");
      out.push('<text class="lab" x="' + ((L2 + R) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "bề mặt so với màng" : "surface over film") + "</text>");
      return out.join("");
    },
  };
})());
